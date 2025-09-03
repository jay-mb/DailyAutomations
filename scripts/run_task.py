from __future__ import annotations

import importlib
import pkgutil
import sys
from argparse import ArgumentParser
from pathlib import Path


# Ensure src/ is on sys.path when running as a module in CI or locally
ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

# Delay importing logging utils until a task runs, so listing works without deps


def list_tasks() -> list[str]:
    import automations.tasks as tasks_pkg

    names: list[str] = []
    for m in pkgutil.iter_modules(tasks_pkg.__path__):
        if not m.ispkg:
            names.append(m.name)
    return sorted(names)


def run_task(task_name: str) -> int:
    # Import logger lazily to avoid requiring rich when just listing tasks
    try:
        from automations.utils.log import get_logger  # noqa: WPS433
    except Exception:  # pragma: no cover - fallback minimal logger
        def get_logger(_name: str):
            class _L:
                def info(self, msg):
                    print(msg)

                def error(self, msg):
                    print(msg, file=sys.stderr)

            return _L()

    log = get_logger("runner")
    try:
        module = importlib.import_module(f"automations.tasks.{task_name}")
    except ModuleNotFoundError:
        log.error(f"Unknown task: {task_name}")
        return 2
    if not hasattr(module, "main"):
        log.error(f"Task '{task_name}' has no main()")
        return 3
    result = module.main()  # type: ignore[attr-defined]
    if result is not None:
        log.info(str(result))
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = ArgumentParser(description="Run a daily automation task")
    parser.add_argument("task", nargs="?", help="Task name to run (omit to list)")
    parser.add_argument("--list", action="store_true", help="List available tasks")
    args = parser.parse_args(argv)

    if args.list or not args.task:
        for name in list_tasks():
            print(name)
        return 0

    return run_task(args.task)


if __name__ == "__main__":
    sys.exit(main())
