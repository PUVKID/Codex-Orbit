"""Preserve existing artwork bytes before replacement; no runtime asset changes."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,shutil

ROOT=Path(__file__).resolve().parents[1]
HISTORY=ROOT/'work/art-history46'

def preserve(path):
    path=Path(path).resolve()
    relative=path.relative_to(ROOT.resolve()).as_posix()
    if not path.is_file():return None
    digest=hashlib.sha256(path.read_bytes()).hexdigest()
    target=HISTORY/'files'/digest[:2]/(digest+path.suffix.lower())
    target.parent.mkdir(parents=True,exist_ok=True)
    if not target.exists():
        pending=target.with_suffix(target.suffix+'.tmp')
        shutil.copyfile(path,pending)
        if hashlib.sha256(pending.read_bytes()).hexdigest()!=digest:
            raise ValueError('Artwork preservation copy mismatch: '+relative)
        pending.replace(target)
    elif hashlib.sha256(target.read_bytes()).hexdigest()!=digest:
        raise ValueError('Artwork history integrity mismatch: '+relative)
    row={'time':datetime.now(timezone.utc).isoformat(),'original':relative,
         'sha256':digest,'preserved':target.relative_to(ROOT).as_posix()}
    with (HISTORY/'index.jsonl').open('a',encoding='utf-8') as stream:
        stream.write(json.dumps(row,ensure_ascii=False)+'\n')
    return row
