from __future__ import annotations

import os
from pathlib import Path

from jira_api.client import JiraClient
from jira_api.config import load_profiles
from jira_api.formatting import format_markdown_digest

from automations.utils.log import get_logger


def main(profile: str | None = None) -> str:
    log = get_logger(__name__)
    profile_name = profile or os.environ.get("JIRA_PROFILE", "personal")

    profiles = load_profiles()
    if profile_name not in profiles:
        available = ", ".join(sorted(profiles)) or "(none configured)"
        msg = f"Unknown Jira profile '{profile_name}'. Available: {available}"
        log.error(msg)
        return msg

    prof = profiles[profile_name]
    if not prof.vault_inbox_path:
        msg = f"Profile '{profile_name}' has no vault_inbox_path configured"
        log.error(msg)
        return msg

    client = JiraClient.from_profile(prof)
    digest = format_markdown_digest(client.get_my_issues(), prof.base_url)

    # A single evolving file, not one per day -- read daily like an inbox/briefing,
    # not an archive of past snapshots.
    out = Path(prof.vault_inbox_path) / "Jira Digest.md"
    out.write_text(digest)

    msg = f"Wrote Jira digest ({profile_name}) to {out}"
    log.info(msg)
    return msg
