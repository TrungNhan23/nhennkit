from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from nhenn.adapters.ctest import CTestAdapter
from nhenn.app.usecases.build_project import BuildOptions, BuildProjectUseCase
from nhenn.domain.errors import ValidationError
from nhenn.domain.models import ProjectConfig


@dataclass
class TestOptions:
    build_dir: Path
    no_build: bool = False
    verbose: bool = False


class TestProjectUseCase:
    def __init__(self, build_usecase: BuildProjectUseCase, ctest: CTestAdapter) -> None:
        self.build_usecase = build_usecase
        self.ctest = ctest

    def execute(self, *, project_root: Path, config: ProjectConfig, options: TestOptions) -> None:
        if not config.test_enabled:
            raise ValidationError("tests are disabled in nhenn.yaml")
        if not options.no_build:
            self.build_usecase.execute(
                project_root=project_root,
                config=config,
                options=BuildOptions(build_dir=options.build_dir),
            )
        if not options.build_dir.exists():
            raise ValidationError(
                f"build directory not found: {options.build_dir}",
                hint='run "nhenn build" first or omit --no-build',
            )
        self.ctest.run(project_root=project_root, build_dir=options.build_dir, verbose=options.verbose)
