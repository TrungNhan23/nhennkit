from __future__ import annotations

from nhenn.adapters.clang_tidy import ClangTidyAdapter
from nhenn.adapters.process import ProcessRunner
from nhenn.app.usecases.static_check_project import StaticCheckOptions, StaticCheckProjectUseCase
from nhenn.domain.config import load_config
from nhenn.services.project_discovery import find_project_root


def run(args, logger) -> int:
    project = find_project_root()
    config = load_config(project.config_path)
    runner = ProcessRunner()
    usecase = StaticCheckProjectUseCase(ClangTidyAdapter(runner))
    files = usecase.execute(
        project_root=project.root,
        config=config,
        options=StaticCheckOptions(fix=args.fix, files=args.files),
    )

    logger.info(f"static check passed for {len(files)} files")
    return 0
