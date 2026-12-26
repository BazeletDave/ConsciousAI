from tempfile import TemporaryDirectory
from pathlib import Path
import subprocess
import unittest
import audit_repository as audit

class AuditTests(unittest.TestCase):
    def test_additive_comparison(self):
        a={"one":("100644","blob","a"),"mirror":("100644","blob","a")}
        b={**a,"new":("100644","blob","b")}
        r=audit.compare(a,b);self.assertTrue(r["purely_additive"]);self.assertEqual(r["unchanged_existing_paths"],2);self.assertEqual(r["base_identical_blob_groups"],1)
    def test_change_delete_and_mode_change_detected(self):
        a={"one":("100644","blob","a"),"two":("100644","blob","b"),"three":("100644","blob","c")}
        b={"one":("100644","blob","z"),"three":("100755","blob","c")}
        r=audit.compare(a,b);self.assertFalse(r["purely_additive"]);self.assertEqual(r["removed_paths"],["two"]);self.assertEqual(r["changed_paths"],["one","three"])
    def test_actual_local_git_trees(self):
        with TemporaryDirectory() as temp:
            root=Path(temp)
            def git(*args):
                return subprocess.check_output(["git","-C",temp,*args],stderr=subprocess.DEVNULL).decode().strip()
            git("init","-q");git("config","user.email","test@example.invalid");git("config","user.name","Synthetic Fixture")
            (root/"paper.md").write_text("original\n");git("add",".");git("commit","-qm","base");base=git("rev-parse","HEAD")
            (root/"new.md").write_text("metadata\n");git("add",".");git("commit","-qm","add");head=git("rev-parse","HEAD")
            self.assertTrue(audit.compare(audit.tree(root,base),audit.tree(root,head))["purely_additive"])
            (root/"paper.md").write_text("changed\n");git("add",".");git("commit","-qm","change");changed=git("rev-parse","HEAD")
            self.assertFalse(audit.compare(audit.tree(root,base),audit.tree(root,changed))["purely_additive"])
            with self.assertRaises(ValueError):audit.tree(root,"--bad")
if __name__=="__main__":unittest.main()
