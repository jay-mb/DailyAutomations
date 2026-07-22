# Python Start-of-Day Automations

A small collection of daily automations wired for local runs, `launchd`, and GitHub Actions.

## Quickstart

- Python 3.12.7 is pinned via `.python-version` (repo root) — this machine's pyenv only has
  3.12.x installed, and `uv`/`python3` (pyenv shims) hard-fail if the pin doesn't match an
  installed version, even when a satisfying one exists.
- Optional: copy `.env.example` to `.env` and fill in secrets for local runs (Gmail, Mongo).
  Jira config is separate — see below.
- Install deps and run a task:

```bash
uv run -q python -m scripts.run_task --list
uv run -q python -m scripts.run_task clean_downloads
```

## Layout

- `src/automations/tasks/*`: individual tasks to run
- `src/automations/utils/*`: shared utilities (logging, secrets)
- `scripts/run_task.py`: simple CLI runner
- `launchd/*.plist`: local scheduling for tasks that write into a local Obsidian vault
  (see below) — install by copying into `~/Library/LaunchAgents/` and `launchctl load`
- `.github/workflows/*`: CI schedules and manual triggers (root-level, working-directory
  set to `daily/`)

## Adding a task

1. Create `src/automations/tasks/my_task.py` with a `main()` function.
2. Run it: `uv run -q python -m scripts.run_task my_task`.

## Jira config (`jira_sync`)

Not environment-variable-based like the other tasks — see `~/jira_automation`'s README for
the profile setup (`~/.config/jira_automation/profiles.yaml` + one env var per profile for
the token). `JIRA_PROFILE` picks which profile a run uses (default `personal`).

## CI

- `daily.yml` runs on a weekday morning schedule (cron in UTC) — it runs every discovered
  task **except** `jira_sync` and `monday_reset`, since both write into a local Obsidian
  vault path a GitHub-hosted runner can't reach. Those two are scheduled locally instead,
  via `launchd` (see `launchd/`).
- `manual.yml` allows ad-hoc runs with a task picker (note: picking `jira_sync` or
  `monday_reset` here will fail for the same local-filesystem reason).

## Notes

- Secrets for most tasks load via environment variables; see
  `src/automations/utils/secrets.py` and `.env.example`.
- Logging uses Rich for nicer local output.
