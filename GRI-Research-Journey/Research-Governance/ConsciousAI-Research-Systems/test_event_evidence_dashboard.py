"""Regression coverage for the event evidence disclosure.

Uses the actual dashboard JavaScript with a minimal DOM fixture, not an
independent browser or iOS WebView test. No external network or source changes.
"""
import json
from pathlib import Path
import re
import shutil
import subprocess
import unittest

ROOT = Path(__file__).resolve().parent

class EventEvidenceDashboardTests(unittest.TestCase):
    def test_native_disclosure_contract(self):
        markup = (ROOT / "dashboard.html").read_text(encoding="utf-8")
        self.assertIn('<details class="event-card event-disclosure" data-event=', markup)
        self.assertIn('</summary><div class="event-dossier">', markup)
        self.assertIn('dossierMarkup(x)', markup)
        self.assertIn('.event-disclosure[open]', markup)
        self.assertNotIn("el.onclick=open", markup)

    @unittest.skipUnless(shutil.which("node"), "Node.js unavailable")
    def test_actual_renderer_and_sources(self):
        markup = (ROOT / "dashboard.html").read_text(encoding="utf-8")
        script = next(s for s in re.findall(r"<script>(.*?)</script>", markup, re.S)
                      if "function renderEvents()" in s)
        records = json.loads((ROOT / "events.json").read_text(encoding="utf-8"))["records"]
        runner = r"""
const {script,records}=JSON.parse(process.argv[1]);
new Function(script);
const prefix=script.slice(0,script.indexOf("function render(){"));
const elements={
 'event-search':{value:''},'event-region':{value:''},'event-limit':{value:'10'},
 events:{},'event-total':{},'event-page':{},'event-prev':{},'event-next':{},details:{}
};
const card={open:true,dataset:{event:records[0].id},addEventListener(name,fn){this[name]=fn}};
const document={getElementById:id=>elements[id],querySelectorAll:()=>[card]};
const render=new Function('document','records','elements',prefix+
 '\nevents=records;renderEvents();return elements.events.innerHTML;');
const assert=(condition,message)=>{if(!condition)throw Error(message)};
const html=render(document,records,elements);
assert((html.match(/<details class=/g)||[]).length===records.length,'Missing cards');
assert((html.match(/class="event-dossier"/g)||[]).length===records.length,'Missing dossiers');
for(const record of records){
 const key='data-event="'+record.id+'"';
 const own=html.slice(html.indexOf(key)).split('</details>')[0];
 assert(own.includes('class="provenance-link"'),'Missing in-card link '+record.id);
 assert(own.includes(record.primary_source_url.replaceAll('&','&amp;')),'Incorrect source '+record.id);
 assert(!own.includes('target="_blank"'),'Popup-dependent link '+record.id);
}
card.toggle();
assert(elements.details.innerHTML.includes(records[0].id),'Selected dossier not synchronized');
elements['event-search'].value='CERT-In';
assert((render(document,records,elements).match(/<details class=/g)||[]).length===1,'Search did not filter');
elements['event-search'].value='';
const unsafe=render(document,[{id:'fixture',title:'<script>alert(1)</script>',verification_status:'unverified',primary_source_url:'javascript:alert(1)'}],elements);
assert(!unsafe.includes('<script>')&&!unsafe.includes('href="javascript:'),'Unsafe markup or URL');
assert(unsafe.includes('Source review pending'),'Unverified status misclassified');
console.log('PASS event disclosures');
"""
        result = subprocess.run(["node", "-e", runner, json.dumps({"script": script, "records": records})],
                                capture_output=True, text=True, timeout=10)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("PASS event disclosures", result.stdout)

if __name__ == "__main__":
    unittest.main()
