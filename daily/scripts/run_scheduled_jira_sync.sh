#!/bin/bash
# Runs jira_sync locally (via launchd) against the "personal" profile. Not for CI --
# see the note in .github/workflows/daily.yml for why.
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_DIR"

export JIRA_PERSONAL_API_TOKEN="$(security find-generic-password -a "$USER" -s jira-automation-personal -w)"

exec /Users/jaredbutz/.pyenv/shims/uv run -q python -m scripts.run_task jira_sync
