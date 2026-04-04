from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class Project:
    root: Path
    config_path: Path


@dataclass
class ProjectConfig:
    version: str
    name: str
    project_type: str
    language: str
    build_system: str = "cmake"
    build_generator: str | None = None
    build_dir: str = ".nhenn/build/default"
    build_profile: str = "debug"
    test_enabled: bool = True
    format_enabled: bool = True
    static_check_enabled: bool = True
    format_paths: list[str] = field(default_factory=lambda: ["src", "include", "tests"])
    static_check_paths : list[str] = field(default_factory=lambda: ["src", "include", "tests"])
    target_default: str = "native"
    cmake_minimum: str = "3.16"
