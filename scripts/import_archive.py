"""Copy exact Git blobs from approved upstream checkout without rerunning experiments."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

REF="486675f8caa8ecf097a5c410d9e1e641a432f727"
PREFIX="paper/csda-numerical-methods-for-cv-I/"
source=Path(sys.argv[1]).resolve()
dest=Path(__file__).resolve().parents[1]
def git(*args):
    return subprocess.check_output(["git","-C",str(source),*args])

assert git("rev-parse","HEAD").decode().strip()==REF
paths=("experiments/","figures/cv_nonconvex/","figures/cv_noisy_sine/",
       "figures/selector_comparison/","figures/order_forecast/",
       "provenance/selector-comparison/")
supplement={"sections/appendix_cv_witness.tex","sections/focused_model.tex",
            "sections/smoothness.tex","sections/focused_criteria.tex",
            "sections/focused_cv_curvature.tex","sections/focused_spectral.tex",
            "sections/focused_cost.tex","sections/focused_refinement.tex",
            "sections/focused_sine.tex","sections/selector_order_forecast.tex",
            "references.bib","algorithmic_references.bib"}
inventory=[]
for entry in git("ls-tree","-r","-z",REF).split(b"\0"):
    if not entry: continue
    meta,raw_path=entry.split(b"\t",1)
    mode,kind,oid=meta.decode().split()
    path=raw_path.decode()
    if kind!="blob": continue
    if path=="LICENSE":
        relative="LICENSE"
    elif path.startswith(PREFIX):
        sub=path[len(PREFIX):]
        if sub.startswith(paths):
            relative=sub
        elif sub in supplement or sub.startswith("tests/"):
            relative="verification/"+sub
        else: continue
    else: continue
    raw=git("cat-file","blob",oid)
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==oid
    assert not raw.startswith(b"version https://git-lfs.github.com/spec/v1")
    target=dest/relative
    target.parent.mkdir(parents=True,exist_ok=True)
    if target.exists() and target.read_bytes()!=raw:
        raise RuntimeError(f"Refusing to overwrite modified archive: {relative}")
    target.write_bytes(raw)
    inventory.append(dict(path=relative,source_path=path,git_blob=oid,size=len(raw),
                          sha256=hashlib.sha256(raw).hexdigest()))
assert all((dest/p/"outputs/profiles.csv").is_file()
           for p in ("experiments/experiment001","experiments/experiment002","experiments/experiment003"))
assert (dest/"figures/order_forecast/order_forecast.pdf").is_file()
report=dict(source_repository="https://github.com/heri-espino/trendestimation",
            source_commit=REF,files=sorted(inventory,key=lambda row:row["path"]))
(dest/"archive_inventory.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
print(f"Imported {len(inventory)} exact Git blobs ({sum(r['size'] for r in inventory):,} bytes).")
