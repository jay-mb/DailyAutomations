# Daily Automations

All automation code lives under `daily/` — see [`daily/README.md`](daily/README.md) for the
full quickstart, task layout, and how to add a new task.

```bash
cd daily
uv run -q python -m scripts.run_task --list
uv run -q python -m scripts.run_task <task_name>
```

## CI

- `.github/workflows/daily.yml` and `.github/workflows/manual.yml` (root-level — GitHub only
  reads workflows at the true repo root) run with `working-directory: daily` and cover weekday
  morning schedules and manual runs.
