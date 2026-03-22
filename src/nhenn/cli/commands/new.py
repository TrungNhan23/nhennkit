from __future__ import annotations

from pathlib import Path

from nhenn.app.usecases.new_project import NewProjectOptions, NewProjectUseCase


def run(args, logger, templates_root: Path) -> int:
    usecase = NewProjectUseCase(templates_root)
    destination = usecase.execute(
        NewProjectOptions(
            name=args.name,
            project_type=args.type,
            template=args.template,
            directory=Path(args.dir).resolve() if args.dir else None,
        )
    )
    logger.info(f"Created project: {args.name}")
    logger.info(f"Location: {destination}")
    logger.info("Next steps:")
    logger.info(f"  cd {destination}")
    logger.info("  nhenn build")
    logger.info("  nhenn test")
    return 0
