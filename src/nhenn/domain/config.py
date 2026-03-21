from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

from nhenn.domain.errors import ConfigError
from nhenn.domain.models import ProjectConfig


def load_config(path: Path) -> ProjectConfig:
    if not path.exists():
        raise ConfigError(f"config file not found: {path}")

    try:
        data: dict[str, Any] = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    except yaml.YAMLError as exc:
        raise ConfigError(f"invalid YAML in {path}", cause=str(exc)) from exc

    version = data.get("version")
    project = data.get("project", {})
    build = data.get("build", {})
    test = data.get("test", {})
    fmt = data.get("format", {})
    targets = data.get("targets", {})
    toolchain = data.get("toolchain", {})

    required = {
        "version": version,
        "project.name": project.get("name"),
        "project.type": project.get("type"),
        "project.language": project.get("language"),
    }
    missing = [key for key, value in required.items() if value in (None, "")]
    if missing:
        raise ConfigError(
            f"missing required config fields: {', '.join(missing)}",
            hint="ensure nhenn.yaml contains version, project.name, project.type, and project.language",
        )

    paths = fmt.get("paths", ["src", "include", "tests"])
    if not isinstance(paths, list) or not all(isinstance(item, str) for item in paths):
        raise ConfigError("format.paths must be a list of strings")

    return ProjectConfig(
        version=int(version),
        name=str(project["name"]),
        project_type=str(project["type"]),
        language=str(project["language"]),
        build_system=str(build.get("system", "cmake")),
        build_generator=build.get("generator"),
        build_dir=str(build.get("build_dir", ".nhenn/build/default")),
        build_profile=str(build.get("profile", "debug")),
        test_enabled=bool(test.get("enabled", True)),
        format_enabled=bool(fmt.get("enabled", True)),
        format_paths=paths,
        target_default=str(targets.get("default", "native")),
        cmake_minimum=str(toolchain.get("cmake_minimum", "3.20")),
    )
