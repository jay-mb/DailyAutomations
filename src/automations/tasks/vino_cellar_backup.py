from __future__ import annotations

from pathlib import Path

from automations.utils.log import get_logger
from automations.utils.secrets import get_mongo_config


def main(output: str | None = None) -> str:
    """Stub: export MongoDB (VinoLog) to CSV."""
    log = get_logger(__name__)
    cfg = get_mongo_config()
    out = Path(output or Path.cwd() / "vinolog_export.csv")
    if not cfg.uri:
        msg = f"Would export mock Mongo data to {out} (MONGO_URI not set)"
    else:
        msg = f"Would connect to {cfg.uri} / {cfg.database} and export to {out}"
    log.info(msg)
    return msg
