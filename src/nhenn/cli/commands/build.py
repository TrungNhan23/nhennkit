from __future__ import annotations

from pathlib import Path

from nhenn.adapters.cmake import CMakeAdapter
from nhenn.adapters.process import ProcessRunner
from nhenn.app.usecases.build_project import BuildOptions, BuildProjectUseCase
from nhenn.domain.config import load_config
from nhenn.services.project_discovery import find_project_root


def run(args, logger) -> int:
    project = find_project_root()
    config = load_config(project.config_path)
    runner = ProcessRunner()
    usecase = BuildProjectUseCase(CMakeAdapter(runner))
    build_dir = Path(args.build_dir or (project.root / config.build_dir)).resolve()
    usecase.execute(
        project_root=project.root,
        config=config,
        options=BuildOptions(build_dir=build_dir, clean=args.clean, jobs=args.jobs),
    )
    logger.info(f"build succeeded: {build_dir}")
    return 0
