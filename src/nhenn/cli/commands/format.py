from __future__ import annotations

from nhenn.adapters.clang_format import ClangFormatAdapter
from nhenn.adapters.process import ProcessRunner
from nhenn.app.usecases.format_project import FormatOptions, FormatProjectUseCase
from nhenn.domain.config import load_config
from nhenn.services.project_discovery import find_project_root


def run(args, logger) -> int:
    project = find_project_root()
    config = load_config(project.config_path)
    runner = ProcessRunner()
    usecase = FormatProjectUseCase(ClangFormatAdapter(runner))
    files = usecase.execute(
        project_root=project.root,
        config=config,
        options=FormatOptions(check=args.check, files=args.files),
    )
    action = "checked" if args.check else "formatted"
    logger.info(f"{action} {len(files)} file(s)")
    return 0
