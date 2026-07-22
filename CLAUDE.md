# CLAUDE.md

DailyAutomations: small personal task-runner framework. All real code lives under
`daily/` (root has no code of its own — see ROADMAP.md for why). Local setup: see
`daily/README.md`.

## Commands

```bash
cd daily
uv run -q python -m scripts.run_task --list      # discover tasks
uv run -q python -m scripts.run_task <task_name>  # run one
```

## Architecture facts that aren't obvious from the code

- **Task discovery is pure convention.** `scripts/run_task.py` imports
  `automations.tasks.<name>` and calls its `main()` — no registry, no decorators. Adding a
  task is just dropping a file with a `main()` in `src/automations/tasks/`.
- **`jira_sync` depends on a separate repo**, `github.com/jay-mb/jira_automation`, pulled
  in via a git URL in `daily/pyproject.toml`. To iterate on that library locally without
  pushing every change, temporarily add to `daily/pyproject.toml`:
  ```toml
  [tool.uv.sources]
  jira-automation = { path = "../../jira_automation", editable = true }
  ```
  **Revert this before committing** — it's a machine-specific path that would break `uv
  sync` anywhere else (CI included, since there's no sibling checkout there). After pushing
  a real change to `jira_automation`, run `uv lock --upgrade-package jira-automation` here
  to pick it up — `uv` pins to a specific commit, it won't auto-follow `HEAD`.
- **Jira profile config lives outside both repos**, at
  `~/.config/jira_automation/profiles.yaml` — deliberately not tracked in git so no
  URL/instance config (even the non-secret parts) travels anywhere via a `git clone`. The
  actual API token is never in that file either — each profile just names an env var
  (`api_token_env`) to read it from. `JIRA_PROFILE` (default `"personal"`) picks which
  profile/vault a run targets.
- **`jira_sync` and `monday_reset` write into a local Obsidian vault path** — that only
  exists on this Mac. `daily.yml`'s CI loop explicitly excludes them (`grep -vE
  '^(jira_sync|monday_reset)$'`) since a GitHub-hosted runner has no access to that
  filesystem and would either error (no token secret) or write into a container that's
  discarded on job exit either way. Real scheduling for these two happens locally via
  `launchd` (see `daily/launchd/`), not GitHub Actions.
- **`jira_sync` writes a single evolving file**, `Jira Digest.md`, replaced in place each
  run (not one per day) — it's meant to be read like a daily briefing, not an archive.
  `format_markdown_digest` stamps a "Last synced" timestamp in the content itself since the
  filename no longer carries the date. Nothing reads back from Obsidian either — checking a
  `- [ ]` box in the note has no effect on the Jira issue. Status changes still happen by
  clicking through to the `browse/{KEY}` link the digest includes.
- **`.python-version` pins `3.12.7`**, not the `>=3.11` in `pyproject.toml` — this machine
  only has 3.12.x installed via pyenv, and `uv`/`python3` are pyenv shims that hard-fail if
  the pinned version isn't installed (`pyenv: version 'X' is not installed`), even with a
  satisfying version present. Don't loosen this back to a bare `3.11` unless `pyenv install
  3.11` has actually been run.

## Rules

- Don't recreate a root-level duplicate of `daily/`'s tree — that duplication existed
  before and was deliberately consolidated away (CI only ever ran `daily/`; root was dead
  weight). One tree, in `daily/`.
- Never put a real Jira API token in `profiles.yaml` or anywhere in either repo — env var
  (or Keychain, for the `launchd` job) only.
- When adding a task, follow the existing shape: `main() -> str`, log via
  `automations.utils.log.get_logger(__name__)`, read secrets via
  `automations.utils.secrets` (env-based) unless it needs multi-instance/profile config
  like `jira_sync`, in which case mirror that pattern instead.
