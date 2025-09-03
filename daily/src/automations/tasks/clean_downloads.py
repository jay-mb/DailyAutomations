from __future__ import annotations

from pathlib import Path
from datetime import datetime, timedelta

from automations.utils.log import get_logger


def main(days_old: int = 14) -> str:
    """Stub: would clean files older than N days in ~/Downloads."""
    log = get_logger(__name__)
    downloads = Path.home() / "Downloads"
    cutoff = datetime.now() - timedelta(days=days_old)
    count = 0
    # For safety, just log what we'd remove.
    for p in downloads.glob("**/*"):
        try:
            if p.is_file() and datetime.fromtimestamp(p.stat().st_mtime) < cutoff:
                count += 1
        except Exception:
            continue
    msg = f"Would clean {count} files older than {days_old}d in {downloads}"
    log.info(msg)
    return msg
