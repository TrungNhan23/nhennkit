from __future__ import annotations

from pathlib import Path

from nhenn.adapters.cmake import CMakeAdapter
from nhenn.adapters.ctest import CTestAdapter
from nhenn.adapters.process import ProcessRunner
from nhenn.app.usecases.build_project import BuildProjectUseCase
from nhenn.app.usecases.test_project import TestOptions, TestProjectUseCase
from nhenn.domain.config import load_config
from nhenn.services.project_discovery import find_project_root


def run(args, logger) -> int:
    project = find_project_root()
    config = load_config(project.config_path)
    runner = ProcessRunner()
    build_usecase = BuildProjectUseCase(CMakeAdapter(runner))
    test_usecase = TestProjectUseCase(build_usecase, CTestAdapter(runner))
    build_dir = Path(args.build_dir or (project.root / config.build_dir)).resolve()
    test_usecase.execute(
        project_root=project.root,
        config=config,
        options=TestOptions(build_dir=build_dir, no_build=args.no_build, verbose=args.verbose),
    )
    logger.info("tests passed")
    return 0
