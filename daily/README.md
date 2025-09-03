# Python Start-of-Day Automations

A small collection of daily automations wired for local runs and GitHub Actions.

## Quickstart

- Ensure Python 3.11+
- Optional: copy `.env.example` to `.env` and fill in secrets for local runs
- Install deps and run a task:

```bash
uv run -q python -m scripts.run_task --list
uv run -q python -m scripts.run_task clean_downloads
```

## Layout

- `src/automations/tasks/*`: individual tasks to run
- `src/automations/utils/*`: shared utilities (logging, secrets)
- `scripts/run_task.py`: simple CLI runner

## CI

Workflows are defined at the repo root and execute with working-directory set to `daily/`.

## Notes

- Secrets are loaded via environment variables; see `src/automations/utils/secrets.py` and `.env.example`.
- Logging uses Rich for nicer local output.
# Python Start-of-Day Automations

A small collection of daily automations wired for local runs and GitHub Actions.

## Quickstart

- Ensure Python 3.11+
- Optional: copy `.env.example` to `.env` and fill in secrets for local runs
- Install deps and run a task:

```bash
# using uv (recommended) — falls back to pip if not available
uv run -q python -m scripts.run_task --help || python -m scripts.run_task --help
```

## Layout

- `src/automations/tasks/*`: individual tasks to run
- `src/automations/utils/*`: shared utilities (logging, secrets)
- `scripts/run_task.py`: simple CLI runner
- `.github/workflows/*`: CI schedules and manual triggers

## Adding a task

1. Create `src/automations/tasks/my_task.py` with a `main()` function.
2. Run it: `uv run -q python -m scripts.run_task my_task` (or `python -m scripts.run_task my_task`).

## CI

- `daily.yml` runs on a weekday morning schedule (cron in UTC).
- `manual.yml` allows ad-hoc runs with a task picker.

## Notes

- Secrets are loaded via environment variables; see `src/automations/utils/secrets.py` and `.env.example`.
- Logging uses Rich for nice local output.