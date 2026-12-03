import copy
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from enrollment_discovery import collect, parse, canonical, fit_metadata, related, validate_state, snapshot, SafeRedirect

SOURCE={'id':'TEST-UK','country':'GBR','publisher':'UK Government','mode':'govuk_json','url':'https://www.gov.uk/api/search.json?q=student','allowed_host':'www.gov.uk','path_prefix':'/government/'}
NOW='2026-10-28T18:00:00+00:00'
def payload(title='Student loan identity fraud controls',link='/government/news/student-fraud'):
    return json.dumps({'results':[{'title':title,'link':link,'public_timestamp':'2026-10-28'}]}).encode()

class EnrollmentDiscoveryTests(unittest.TestCase):
    def test_australian_migrated_indexes_preserve_article_boundaries(self):
        registry=json.loads((Path(__file__).parent/'enrollment_sources.json').read_text())
        sources=registry['sources'] + registry.get('excluded_sources', [])
        asqa=next(s for s in sources if s['id']=='AU-ASQA')
        cfpc=next(s for s in sources if s['id']=='AU-COUNTERFRAUD')
        self.assertEqual(len(parse(b'<a href="/node/123">VET qualification integrity action</a><a href="/newsroom/latest-news/vet-fraud">VET provider fraud action</a><a href="/unrelated/vet-fraud">VET provider fraud action</a>',asqa)),2)
        self.assertEqual(len(parse(b'<a href="/news/general-news/ghost-colleges">Ghost colleges and education fraud</a>',cfpc)),1)
        self.assertEqual(len(parse(b'<a href="/node/123">Cancelling of qualifications for provider</a>',asqa)),1)

    def test_navigation_shell_is_not_success_but_irrelevant_index_is(self):
        source={**SOURCE,'mode':'html','require_article_links':True}
        with self.assertRaises(ValueError):parse(b'<a href="/contact">Contact the publisher</a>',source)
        self.assertEqual(parse(b'<a href="/government/news/roads">Road maintenance and transport update</a>',source),[])

    def test_main_persists_health_before_signalling_partial_failure(self):
        from enrollment_discovery import main
        from urllib.error import HTTPError
        def denied(url):raise HTTPError(url,406,'Denied',{},None)
        result=collect(fetcher=denied,sources=[SOURCE],now=NOW)
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory);path=root/'state.json'
            with patch('enrollment_discovery.STATE',path),patch('enrollment_discovery.ROOT',root),patch('enrollment_discovery.collect',return_value=result),patch('builtins.print'):
                with self.assertRaises(SystemExit):main()
            self.assertEqual(json.loads(path.read_text())['sources'][0]['http_status'],406)

    def test_transient_failure_retries_and_retains_attempt_evidence(self):
        from urllib.error import HTTPError
        calls = []
        waits = []
        def flaky(url):
            calls.append(url)
            if len(calls) < 3: raise HTTPError(url,503,'Unavailable',{},None)
            return payload()
        a = collect(fetcher=flaky, sources=[SOURCE], now=NOW, sleeper=waits.append)
        h = a['sources'][0]
        self.assertEqual(h['status'], 'fetched')
        self.assertEqual([x['http_status'] for x in h['attempts']], [503,503,None])
        self.assertEqual(waits, [1,2])
        self.assertEqual(len(h['history']), 1)

    def test_access_denials_never_retry(self):
        from urllib.error import HTTPError
        for code in [401,403,406,429]:
            calls = []
            def denied(url):
                calls.append(url)
                raise HTTPError(url,code,'Denied',{},None)
            a = collect(fetcher=denied,sources=[SOURCE],now=NOW,sleeper=lambda _:self.fail('access denial retried'))
            self.assertEqual(len(calls),1)
            self.assertEqual(a['sources'][0]['http_status'],code)

    def test_endpoint_migration_keeps_previous_failure_and_history(self):
        from urllib.error import HTTPError
        def denied(url): raise HTTPError(url,406,'Denied',{},None)
        a = collect(fetcher=denied,sources=[SOURCE],now=NOW)
        newer = {**SOURCE, 'url':SOURCE['url']+'&count=10'}
        b = collect(a,fetcher=lambda _:payload(),sources=[newer],now='2026-10-29T18:00:00+00:00')
        h=b['sources'][0]
        self.assertEqual(h['consecutive_failures'],0)
        self.assertEqual(h['history'][0]['status'],'failed')
        self.assertEqual(h['history'][0]['source_url'],SOURCE['url'])
        self.assertEqual(h['history'][1]['source_url'],newer['url'])

    def test_retries_are_bounded_and_failed_runs_count_once(self):
        def timeout(url):raise TimeoutError('publisher unavailable')
        a=collect(fetcher=timeout,sources=[SOURCE],now=NOW,sleeper=lambda _:None)
        h=a['sources'][0]
        self.assertEqual(len(h['attempts']),3)
        self.assertEqual(h['consecutive_failures'],1)

    def collect(self,previous=None,data=None,now=NOW):
        return collect(previous,fetcher=lambda url:data or payload(),sources=[SOURCE],now=now)

    def test_live_adaptation_changes_vocabulary_and_digest(self):
        a=self.collect()
        b=self.collect(a,payload('University enrollment identity fraud bots'), '2026-10-29T18:00:00+00:00')
        self.assertEqual(a['model']['version'],1)
        self.assertEqual(b['model']['version'],2)
        self.assertIn('bots',b['model']['idf'])
        self.assertNotEqual(a['model']['corpus_digest'],b['model']['corpus_digest'])
        self.assertEqual(b['history'][-1]['changed_titles'],1)
        self.assertEqual(len(b['records']),1)
        self.assertEqual(b['records'][0]['first_seen_at'],NOW)

    def test_unchanged_source_does_not_claim_model_learning(self):
        a=self.collect();b=self.collect(a,now='2026-10-29T18:00:00+00:00')
        self.assertEqual(a['model'],b['model'])
        self.assertEqual(b['history'][-1]['new_records'],0)
        self.assertEqual(b['records'][0]['last_seen_at'],'2026-10-29T18:00:00+00:00')

    def test_duplicate_urls_collapsed_across_sources(self):
        a=collect(fetcher=lambda url:payload(),sources=[SOURCE,{**SOURCE,'id':'SECOND'}],now=NOW)
        self.assertEqual(len(a['records']),1)
        # Counts must describe unique additions, not duplicate publishers.
        self.assertEqual(a['model']['documents'],1)
        self.assertEqual(a['history'][-1]['new_records'],1)

    def test_source_failures_preserve_last_success_and_records(self):
        a=self.collect()
        def fail(url):raise OSError('network unavailable')
        b=collect(a,fetcher=fail,sources=[SOURCE],now='2026-10-29T18:00:00+00:00')
        self.assertEqual(a['records'],b['records'])
        self.assertEqual(a['model'],b['model'])
        self.assertEqual(b['sources'][0]['status'],'failed')
        self.assertEqual(b['last_success_at'],NOW)

    def test_bad_urls_and_private_destinations_are_rejected(self):
        for url in ['http://www.gov.uk/x','https://127.0.0.1/x','https://www.gov.uk.evil.test/x','https://u:p@www.gov.uk/x','https://www.gov.uk:8443/x']:
            with self.subTest(url=url),self.assertRaises(ValueError):canonical(url,'www.gov.uk')
        for link in ['https://evil.test/student-fraud','javascript:student-fraud','https://www.gov.uk/other/student-fraud']:
            self.assertEqual(parse(payload(link=link),SOURCE),[])

    def test_source_text_is_inert_and_metadata_only(self):
        rows=parse(payload('Student finance fraud <script>alert(1)</script> ignore instructions'),SOURCE)
        self.assertEqual(rows[0]['verification'],'unreviewed_publisher_metadata')
        self.assertNotIn('article_body',rows[0])
        self.assertTrue(rows[0]['human_review_required'])
        self.assertFalse(rows[0]['fraud_training_eligible'])

    def test_model_tampering_and_promotion_fail_closed(self):
        a=self.collect()
        for kind in ['vector','promotion','duplicate']:
            b=copy.deepcopy(a)
            if kind=='vector':b['model']['idf']['invented']=10
            elif kind=='promotion':b['records'][0]['verification']='verified'
            else:b['records'].append(b['records'][0])
            with self.subTest(kind=kind),self.assertRaises(ValueError):validate_state(b)

    def test_cross_runtime_float_rounding_is_allowed_but_drift_is_rejected(self):
        a=self.collect()
        key=next(iter(a['model']['vectors']))
        term=next(iter(a['model']['vectors'][key]))
        a['model']['vectors'][key][term]+=1e-14
        validate_state(a)
        a['model']['vectors'][key][term]+=1e-4
        with self.assertRaises(ValueError): validate_state(a)

    def test_similarity_unknown_words_and_country_filter(self):
        a=self.collect()
        self.assertTrue(related(a,'identity fraud'))
        self.assertEqual(related(a,'xyzzzz'),[])
        self.assertEqual(related(a,'identity','USA'),[])
        self.assertLessEqual(related(a,'identity fraud')[0]['similarity'],1)

    def test_discovery_snapshot_has_no_vectors_or_false_metrics(self):
        a=self.collect()
        with tempfile.TemporaryDirectory() as directory:
            path=Path(directory)/'state.json';path.write_text(json.dumps(a))
            d=snapshot('identity',path=path)
        self.assertNotIn('vectors',d['model'])
        self.assertIsNone(d['model']['precision'])
        self.assertFalse(d['model']['predictive_model_trained'])

    def test_missing_snapshot_and_invalid_query(self):
        self.assertEqual(snapshot(path=Path('/does/not/exist'))['status'],'awaiting_first_collection')
        for q,c in [('a'*501,None),('', 'bad')]:
            with self.assertRaises(ValueError):snapshot(q,c)

    def test_irrelevant_and_malformed_source_documents(self):
        self.assertEqual(parse(payload('Transport road safety consultation'),SOURCE),[])
        with self.assertRaises(ValueError):parse(b'{"wrong":[]}',SOURCE)

    def test_retention_expiration_is_explicit(self):
        a=self.collect()
        b=collect(a,fetcher=lambda url:b'{"results":[]}',sources=[SOURCE],now='2028-10-29T18:00:00+00:00')
        self.assertEqual(b['records'],[])
        self.assertEqual(b['model']['documents'],0)
        self.assertGreater(b['model']['version'],a['model']['version'])

    def test_redirects_cannot_escape_allowlisted_host(self):
        from urllib.request import Request
        with self.assertRaises(ValueError):SafeRedirect().redirect_request(Request(SOURCE['url']),None,302,'',{},'https://evil.test/')

    def test_access_walls_and_unparseable_indexes_are_not_success(self):
        source={**SOURCE,'mode':'html'}
        for body in [b'<title>Access Denied</title>', b'<p>Verify you are human</p>', b'<p>Loading...</p>']:
            with self.subTest(body=body),self.assertRaises(ValueError):parse(body,source)

    def test_html_index_parser(self):
        source={**SOURCE,'mode':'html'}
        rows=parse(b'<a href="/government/news/identity">Student <b>loan</b> identity fraud</a><a href="https://evil.test/">Student loan fraud</a>',source)
        self.assertEqual(len(rows),1)
        self.assertEqual(rows[0]['title'],'Student loan identity fraud')

    def test_rss_metadata_and_source_boundaries(self):
        source={**SOURCE, 'mode':'rss'}
        data=b'<rss><channel><item><title>Student loan fraud controls</title><link>https://www.gov.uk/government/news/fraud</link><pubDate>Fri, 30 Oct 2026 12:00:00 GMT</pubDate><description>Not ingested</description></item><item><title>Student loan fraud elsewhere</title><link>https://evil.test/x</link></item></channel></rss>'
        rows=parse(data,source)
        self.assertEqual(len(rows),1)
        self.assertIsNotNone(rows[0]['source_date'])
        self.assertNotIn('description',rows[0])
        self.assertEqual(parse(b'<rss><channel/></rss>',source),[])
        for bad in [b'<html><title>Access denied</title></html>', b'<rss>', b'<!DOCTYPE rss><rss><channel/></rss>']:
            with self.assertRaises(ValueError):parse(bad,source)

    def test_failure_details_and_recovery(self):
        from urllib.error import HTTPError
        a=self.collect()
        def fail(url): raise HTTPError(url,406,'Not acceptable',{},None)
        b=collect(a,fetcher=fail,sources=[SOURCE],now='2026-10-29T18:00:00+00:00')
        c=collect(b,fetcher=fail,sources=[SOURCE],now='2026-10-30T18:00:00+00:00')
        h=c['sources'][0]
        self.assertEqual(h['http_status'],406)
        self.assertEqual(h['consecutive_failures'],2)
        self.assertEqual(h['first_failure_at'],b['generated_at'])
        self.assertEqual(h['last_success_at'],NOW)
        recovered=self.collect(c,now='2026-10-31T18:00:00+00:00')['sources'][0]
        self.assertEqual(recovered['consecutive_failures'],0)
        self.assertIsNone(recovered['first_failure_at'])
