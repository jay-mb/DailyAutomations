# Roadmap

## Live today

- **Task runner** (`daily/scripts/run_task.py`) — discovers any `automations.tasks.<name>`
  with a `main()`, runs it via `uv run -q python -m scripts.run_task <name>`.
- **`jira_sync`** — the only task with a real implementation right now. Pulls issues
  assigned to you from a configured Jira instance (via the separate `jira_automation`
  library) and writes a Markdown digest into an Obsidian vault's `Inbox/`. Scheduled
  weekday mornings via `launchd` (`daily/launchd/`) for the `personal` profile; excluded
  from the GitHub Actions cron since it needs a local filesystem path.
- **Everything else in `src/automations/tasks/`** (`gmail_digest`, `monday_reset`,
  `surf_report`, `vino_cellar_backup`, `clean_downloads`) is still a stub — logs what it
  would do, no real integration yet.

## Open decisions on `jira_sync`

- **Dated file per run vs. one evolving note.** Currently every run writes a new
  `Jira Digest {date}.md`; nothing consolidates across days. Worth revisiting once/if
  Dataview queries (see below) want to aggregate across them — that's actually a reason to
  *keep* dated files rather than collapse to one note.
- **`work` profile is still a placeholder** in `~/.config/jira_automation/profiles.yaml` —
  blocked on being on a work machine, plus confirming the employer allows personal Jira API
  tokens at all (some orgs restrict to OAuth/Connect apps only).
- **No write-back.** Checking a task off in Obsidian doesn't transition the Jira issue —
  see `bi-directional-jira-sync.md` below if that's ever wanted.

## Backlog index

Ideas live one-per-file in `~/Documents/work/Backlog/` (see that folder's own `README.md`
for the convention). Listed here so they don't get lost the way `jira-api-obsidian-automation.md`
did — it sat untouched for a while before becoming `jira_sync`:

| Idea | Status |
|---|---|
| `jira-api-obsidian-automation.md` | ✅ Active — built as `jira_sync` (this repo) |
| `bi-directional-jira-sync.md` | 🟡 Backlog — write-back (Obsidian → Jira), deliberately deferred, needs a safety/dry-run mechanism |
| `weekly-review-dataview.md` | 🟡 Backlog — needs the Dataview plugin installed first |
| `context-aware-task-views.md` | 🟡 Backlog — same Dataview dependency |
| `personal-vault-heatlh-check.md` | 🟡 Backlog — monthly vault audit ritual |
| `scratchpad-workbench-note-structure.md` | 🟡 Backlog |
| `git-based-vault-automation.md` | 🟡 Backlog |
| `automate-daily-note-migration.md` | 🟡 Backlog |
| `surf-app-obsidian-export.md` | 🟡 Backlog |
