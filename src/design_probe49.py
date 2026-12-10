"""Finite anonymous-download check in a new, explicit diagnostic directory."""
import argparse,json,sys,time
from pathlib import Path
from datetime import date

def run(argv):
    parser=argparse.ArgumentParser()
    parser.add_argument('--design-sync-probe',action='store_true')
    parser.add_argument('--data-dir',type=Path,required=True)
    args=parser.parse_args(argv)
    directory=args.data_dir.absolute()
    if directory.exists() or any(p.is_symlink() or (hasattr(p,'is_junction') and p.is_junction()) for p in directory.parents):
        raise ValueError('A new diagnostic directory is required')
    directory.mkdir(parents=False)
    from PySide6.QtCore import QCoreApplication
    from design_sync47 import DesignSync
    application=QCoreApplication.instance() or QCoreApplication([])
    root=Path(getattr(sys,'_MEIPASS',Path(__file__).resolve().parents[1]))
    service=DesignSync(directory,json.loads((root/'assets/design-channel47.json').read_bytes()))
    started=time.monotonic()
    try:
        result=service.refresh(date.today().isoformat()[:7])
        result.update(ok=result.get('state') in ('current','updated'),
            markers=len(list(service.root.glob('*.active.json'))))
    except Exception as error:
        import traceback
        result={'ok':False,'error':type(error).__name__,'http_status':getattr(error,'code',None),
                'message':str(error)[:600],'traceback':traceback.format_exc()}
    result.update(frozen=bool(getattr(sys,'frozen',False)),actual_anonymous_network=True,
        elapsed_seconds=round(time.monotonic()-started,3),installed_user_cache_modified=False)
    (directory/'design-result.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    return 0 if result['ok'] else 1
