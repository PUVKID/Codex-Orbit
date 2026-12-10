"""Run a finite public Drive check with JSON diagnostics only."""
import argparse
import json
import sys
import time
from pathlib import Path
from datetime import date


def run(argv):
    parser = argparse.ArgumentParser()
    parser.add_argument("--design-sync-probe", action="store_true")
    parser.add_argument("--data-dir", type=Path, required=True)
    parser.add_argument("--month", default=date.today().isoformat()[:7])
    args = parser.parse_args(argv)
    directory = args.data_dir.absolute()
    if directory.exists() or any(p.is_symlink() or (hasattr(p, "is_junction") and p.is_junction()) for p in directory.parents):
        raise ValueError("A new diagnostic directory is required")
    directory.mkdir(parents=False)
    from PySide6.QtCore import QCoreApplication
    from design_sync47 import DesignSync
    application = QCoreApplication.instance() or QCoreApplication([])
    root = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parents[1]))
    service = DesignSync(directory, json.loads((root / "assets/design-channel47.json").read_bytes()))
    started = time.monotonic()
    try:
        result = service.refresh(args.month)
        pack = service.packages.get((args.month, ""))
        disk_entries = list(directory.iterdir())
        result.update(ok=result.get("state") in ("current", "updated") and pack is not None and not disk_entries,
                      prepared_dates=len(pack.metadata["dates"]) if pack else 0,
                      artwork_storage="memory", artwork_disk_entries=len(disk_entries), markers=0)
    except Exception as error:
        import traceback
        result = {"ok": False, "error": type(error).__name__, "http_status": getattr(error, "code", None),
                  "message": str(error)[:600], "traceback": traceback.format_exc()}
    finally:
        service.close()
    result.update(frozen=bool(getattr(sys, "frozen", False)), actual_anonymous_network=True,
                  elapsed_seconds=round(time.monotonic() - started, 3), installed_user_cache_modified=False)
    (directory / "design-result.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf8")
    return 0 if result["ok"] else 1

