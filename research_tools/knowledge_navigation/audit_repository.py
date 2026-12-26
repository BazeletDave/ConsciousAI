"""Compare two local Git commits without touching the working tree or fetching.
Used only for the additive pilot; future legitimate changes require a new audit baseline.
"""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import subprocess

def tree(repo, revision):
    if not re.fullmatch(r"[0-9a-f]{40}",revision):
        raise ValueError("explicit full commit SHA required")
    raw=subprocess.check_output(["git","-C",str(repo),"ls-tree","-r","-z","--full-tree",revision])
    result={}
    for record in raw.split(b"\0"):
        if not record:continue
        meta,path=record.split(b"\t",1); mode,kind,blob=meta.decode().split()
        # Preserve Git object identity and file mode, including symlinks and submodules.
        result[path.decode("utf-8","surrogateescape")]=(mode,kind,blob)
    return result

def compare(before,after):
    removed=sorted(set(before)-set(after))
    changed=sorted(p for p in before.keys() & after.keys() if before[p]!=after[p])
    added=sorted(set(after)-set(before))
    groups=Counter(record[2] for record in before.values() if record[1]=="blob")
    return {"base_entries":len(before),"candidate_entries":len(after),"unchanged_existing_paths":len(before)-len(changed)-len(removed),"removed_paths":removed,"changed_paths":changed,"added_paths":added,"base_identical_blob_groups":sum(n>1 for n in groups.values()),"base_duplicate_blob_path_occurrences":sum(n-1 for n in groups.values()),"purely_additive":not removed and not changed}
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("base");p.add_argument("candidate");p.add_argument("--repo",type=Path,default=Path(__file__).resolve().parents[2])
    args=p.parse_args()
    result=compare(tree(args.repo,args.base),tree(args.repo,args.candidate))
    print(json.dumps(result,indent=2));raise SystemExit(0 if result["purely_additive"] else 1)
if __name__=="__main__":main()
