from __future__ import annotations

from automations.utils.log import get_logger


def main(location: str = "San Francisco, CA") -> str:
    """Stub: fetch surf/tide snapshot for SF beaches."""
    log = get_logger(__name__)
    msg = f"Surf report for {location}: swell 3-4ft, tide mid (mock)"
    log.info(msg)
    return msg
