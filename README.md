# Daily Automations

Daily automations live under the `daily/` folder and are wired for local runs and GitHub Actions.

## Quickstart

- Ensure Python 3.11+
- In `daily/`, copy `.env.example` to `.env` and fill in secrets for local runs
- Install deps and run a task:

```bash
cd daily
uv run -q python -m scripts.run_task --help || python -m scripts.run_task --help
```

## Layout

- `daily/src/automations/tasks/*`: individual tasks
- `daily/src/automations/utils/*`: shared utilities (logging, secrets)
- `daily/scripts/run_task.py`: simple CLI runner
- `.github/workflows/*`: CI schedules and manual triggers (root-level, run from `daily/`)

## Adding a task

1. Create `daily/src/automations/tasks/my_task.py` with a `main()` function.
2. Run it: `cd daily && uv run -q python -m scripts.run_task my_task`.

## CI

- Root workflows run with `working-directory: daily` and cover weekday morning schedules and manual runs.

## Notes

- Secrets are loaded via environment variables; see `daily/src/automations/utils/secrets.py` and `daily/.env.example`.
- Logging uses Rich for local output.
