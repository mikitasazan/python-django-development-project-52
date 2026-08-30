#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys
from pathlib import Path


def use_project_python():
    """Run management commands with the project's uv environment."""
    project_root = Path(__file__).resolve().parent
    candidates = (
        project_root / ".venv" / "bin" / "python",
        project_root.parent / ".venv" / "bin" / "python",
    )
    project_python = next((path for path in candidates if path.exists()), None)
    if project_python and Path(sys.executable).resolve() != project_python.resolve():
        os.execv(str(project_python), [str(project_python), *sys.argv])


def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'task_manager.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    use_project_python()
    main()
