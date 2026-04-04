from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from nhenn.adapters.clang_tidy import ClangTidyAdapter
from nhenn.domain.errors import ValidationError
from nhenn.domain.models import ProjectConfig
from nhenn.services.file_selector import collect_source_files


@dataclass
class StaticCheckOptions:
    fix: bool = False
    files: list[str] | None = None


class StaticCheckProjectUseCase:
    def __init__(self, formatter: ClangTidyAdapter) -> None:
        self.formatter = formatter

    def execute(self, *, project_root: Path, config: ProjectConfig, options: StaticCheckOptions) -> list[Path]:
        if not config.static_check_enabled:
            raise ValidationError("static check is disabled in nhenn.yaml")
        
        candidate_paths = options.files or config.static_check_paths
        files = collect_source_files(project_root, candidate_paths)
        
        if not files:
            raise ValidationError("no source files found to static check")

        result = self.formatter.static_code_check(files, check=not options.fix)
        
        if result and result.returncode != 0:
            raise ValidationError(
                "static check failed",
                hint="run 'nhenn check' to inspect diagnostics",
                cause=result.stderr or result.stdout,
            )
        return files
