from __future__ import annotations

from pathlib import Path

from automations.utils.log import get_logger
from automations.utils.secrets import get_jira_config


def main(output: str | None = None) -> str:
    """Stub: pull AVRD/VST statuses and write a CSV file."""
    log = get_logger(__name__)
    cfg = get_jira_config()
    out = Path(output or Path.cwd() / "jira_statuses.csv")
    if not (cfg.base_url and cfg.email and cfg.api_token):
        msg = f"Would write mock CSV to {out} (JIRA creds not set)"
    else:
        msg = f"Would sync JIRA from {cfg.base_url} and write to {out}"
    log.info(msg)
    return msg
