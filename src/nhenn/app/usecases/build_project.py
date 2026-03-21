from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import shutil

from nhenn.adapters.cmake import CMakeAdapter
from nhenn.domain.models import ProjectConfig


@dataclass
class BuildOptions:
    build_dir: Path
    clean: bool = False
    jobs: int | None = None


class BuildProjectUseCase:
    def __init__(self, cmake: CMakeAdapter) -> None:
        self.cmake = cmake

    def execute(self, *, project_root: Path, config: ProjectConfig, options: BuildOptions) -> Path:
        if options.clean and options.build_dir.exists():
            shutil.rmtree(options.build_dir)
        self.cmake.configure(project_root=project_root, build_dir=options.build_dir, config=config)
        self.cmake.build(project_root=project_root, build_dir=options.build_dir, jobs=options.jobs)
        return options.build_dir
