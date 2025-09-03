from __future__ import annotations

from datetime import date
from pathlib import Path

from automations.utils.log import get_logger


def main(vault_path: str | None = None) -> str:
    """Stub: create/update an Obsidian weekly note for Monday."""
    log = get_logger(__name__)
    vault = Path(vault_path or (Path.home() / "Obsidian"))
    week = date.today().isocalendar()
    note_name = f"week-{week.year}-W{week.week:02d}.md"
    note_path = vault / "Daily" / note_name
    msg = f"Would create/update Obsidian note: {note_path}"
    log.info(msg)
    return msg
