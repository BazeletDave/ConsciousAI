"""Local unit and checked-in catalog regression tests; no network."""
import copy
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
import knowledge_navigation as nav

class NavigationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest=nav.read_json(nav.HERE/"manifest.json")
        cls.catalog=nav.load_catalog()
        cls.cases=nav.read_json(nav.HERE/"benchmark_cases.json")

    def fixture(self, root):
        path="GRI-Research-Journey/test-fixture.md"
        f=root/path;f.parent.mkdir(parents=True);data=b"# Synthetic navigation fixture\n\nNo research assertions.\n";f.write_bytes(data)
        row=copy.deepcopy(self.manifest["records"][0])
        row.update({"id":"GRI-KN-FIXTURE","path":path,"expected_git_blob":nav.git_blob(data),"anchors":["# Synthetic navigation fixture"],"section_terms":{}})
        m={**self.manifest,"records":[row],"relationships":[]}
        return m,f,data

    def test_catalog_rebuild_is_exact_and_no_source_changes(self):
        before={r["path"]:nav.safe_file(nav.REPO,r["path"]).read_bytes() for r in self.manifest["records"]}
        self.assertEqual(nav.build(nav.REPO,self.manifest),self.catalog)
        self.assertEqual(before,{p:nav.safe_file(nav.REPO,p).read_bytes() for p in before})

    def test_all_pinned_urls_hashes_and_locators(self):
        for r in self.catalog["records"]:
            data=nav.safe_file(nav.REPO,r["path"]).read_bytes()
            self.assertEqual(nav.git_blob(data),r["expected_git_blob"])
            self.assertEqual(nav.sha256(data).hexdigest(),r["source_sha256"])
            self.assertTrue(r["pinned_url"].startswith("https://github.com/BazeletDave/ConsciousAI/blob/"+self.catalog["base_commit"]+"/"))
            lines=data.decode().splitlines()
            for a in r["locators"]:
                self.assertTrue(1<=a["first_line"]<=a["last_line"]<=len(lines))
                if r["role"]!="calculation_register":
                    self.assertEqual(lines[a["first_line"]-1].lstrip("# ").strip(),a["label"])
            self.assertNotIn("passages",r)
            self.assertNotIn("content",r)
            self.assertTrue(r["evidence_limits"])
            self.assertIn("no assurance promotion",r["source_review_status"])

    def test_duplicate_id(self):
        m=copy.deepcopy(self.manifest);m["records"].append(copy.deepcopy(m["records"][0]))
        with self.assertRaisesRegex(ValueError,"duplicate"):nav.validate_manifest(m)
    def test_duplicate_blob_even_with_different_id_and_path(self):
        m=copy.deepcopy(self.manifest);r=copy.deepcopy(m["records"][0]);r.update(id="GRI-KN-OTHER",path="GRI-Research-Journey/other.md");m["records"].append(r)
        with self.assertRaisesRegex(ValueError,"duplicate"):nav.validate_manifest(m)
    def test_dangling_edge(self):
        m=copy.deepcopy(self.manifest);m["relationships"][0]["to"]="GRI-KN-MISSING"
        with self.assertRaisesRegex(ValueError,"relationship"):nav.validate_manifest(m)
    def test_unknown_relationship(self):
        m=copy.deepcopy(self.manifest);m["relationships"][0]["type"]="proves_causation"
        with self.assertRaisesRegex(ValueError,"relationship"):nav.validate_manifest(m)

    def test_stale_source_fails_closed_without_overwriting_it(self):
        with TemporaryDirectory() as d:
            m,f,_=self.fixture(Path(d)); changed=b"# Changed source\n";f.write_bytes(changed)
            with self.assertRaisesRegex(ValueError,"stale source"):nav.build(Path(d),m)
            self.assertEqual(f.read_bytes(),changed)
    def test_wrong_or_ambiguous_locator(self):
        with TemporaryDirectory() as d:
            m,f,_=self.fixture(Path(d));m["records"][0]["anchors"]=["# Absent"]
            with self.assertRaisesRegex(ValueError,"heading"):nav.build(Path(d),m)
            m["records"][0]["anchors"]=["# Synthetic navigation fixture"];b=f.read_bytes()*2;f.write_bytes(b);m["records"][0]["expected_git_blob"]=nav.git_blob(b)
            with self.assertRaisesRegex(ValueError,"ambiguous"):nav.build(Path(d),m)
    def test_restricted_and_unsafe_paths(self):
        with TemporaryDirectory() as d:
            root=Path(d);m,f,_=self.fixture(root)
            for path in ("GRI-Research-Journey/../outside.md","GRI-Research-Journey/private/notes.md","/tmp/external.md","GRI-Research-Journey/source_snapshots/copy.md","GRI-Research-Journey/coursework/example.md"):
                with self.subTest(path=path),self.assertRaisesRegex(ValueError,"scope"):nav.safe_file(root,path)
            symlink=f.parent/"alias.md";symlink.symlink_to(f)
            with self.assertRaisesRegex(ValueError,"symlink"):nav.safe_file(root,symlink.relative_to(root).as_posix())
    def test_catalog_digest_detects_accidental_tampering(self):
        with TemporaryDirectory() as d:
            p=Path(d)/"catalog.json";data=copy.deepcopy(self.catalog);data["records"][0]["title"]="changed";p.write_text(json.dumps(data))
            with self.assertRaisesRegex(ValueError,"digest"):nav.load_catalog(p)
    def test_json_companion_relationship_not_second_observation(self):
        r=nav.resolve(self.catalog,"GRI-KN-CYB-DEC26-DATA")
        self.assertEqual(r["record"]["role"],"calculation_register")
        self.assertIn({"from":"GRI-KN-CYB-DEC26-DATA","type":"structured_companion_of","to":"GRI-KN-CYB-DEC26"},r["relationships"])
        self.assertEqual(nav.resolve(self.catalog,"GRI-KN-NOT-IN-PILOT")["status"],"not_in_pilot")
    def test_known_routing_cases_top3(self):
        for c in self.cases["cases"]:
            with self.subTest(case=c["id"]):
                hit=nav.search(self.catalog,c["query"],include_companions=False)["results"]
                self.assertTrue(set(c["expected"])&{r["id"] for r in hit[:3]})
    def test_section_routing(self):
        for c in self.cases["section_cases"]:
            with self.subTest(query=c["query"]):
                first=nav.search(self.catalog,c["query"])["results"][0]
                self.assertEqual((first["id"],first["locator"]),(c["expected_id"],c["expected_heading"]))
    def test_unknown_and_out_of_scope(self):
        for q in self.cases["negative_cases"]:
            self.assertEqual(nav.search(self.catalog,q)["results"],[])
    def test_scope_and_input_validation(self):
        with self.assertRaises(ValueError):nav.search(self.catalog,"",limit=5)
        with self.assertRaises(ValueError):nav.search(self.catalog,"test",limit=21)
        with self.assertRaises(ValueError):nav.search(self.catalog,"test",family="../private")
        hits=nav.search(self.catalog,"Cybercab Facebook views",family="cybercab_engagement")["results"]
        self.assertTrue(hits and all(r["family"]=="cybercab_engagement" for r in hits))
    def test_benchmark_reproducible(self):
        import benchmark_navigation
        self.assertEqual(benchmark_navigation.run(),nav.read_json(nav.HERE/"benchmark_results.json"))
if __name__=="__main__":
    unittest.main()
