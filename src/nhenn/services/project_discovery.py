from __future__ import annotations

from pathlib import Path

from nhenn.domain.errors import ProjectNotFoundError
from nhenn.domain.models import Project


CONFIG_FILE = "nhenn.yaml"


def find_project_root(start: Path | None = None) -> Project:
    current = (start or Path.cwd()).resolve()
    for candidate in [current, *current.parents]:
        config_path = candidate / CONFIG_FILE
        if config_path.exists():
            return Project(root=candidate, config_path=config_path)
    raise ProjectNotFoundError(
        "could not find nhenn project root",
        hint="run this command inside a project containing nhenn.yaml",
    )
