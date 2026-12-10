"""Validate each imported file against its original SHA-256 and Git blob."""
import hashlib
import json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
inventory=json.loads((root/"archive_inventory.json").read_text(encoding="utf-8"))
assert inventory["source_commit"]=="486675f8caa8ecf097a5c410d9e1e641a432f727"
for row in inventory["files"]:
    raw=(root/row["path"]).read_bytes()
    assert len(raw)==row["size"],row["path"]
    assert hashlib.sha256(raw).hexdigest()==row["sha256"],row["path"]
    assert hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==row["git_blob"],row["path"]
print(f"Verified {len(inventory['files'])} archived files.")
