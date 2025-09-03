from __future__ import annotations

from automations.utils.log import get_logger
from automations.utils.secrets import get_gmail_config


def main() -> str:
    """Stub: summarize unread counts and labels using Gmail API."""
    log = get_logger(__name__)
    cfg = get_gmail_config()
    if not cfg.api_key:
        log.warning("GMAIL_API_KEY not set; returning mock digest")
        summary = "Gmail digest: 0 unread, labels: []"
    else:
        summary = "Gmail digest: mock data (API integration pending)"
    log.info(summary)
    return summary
