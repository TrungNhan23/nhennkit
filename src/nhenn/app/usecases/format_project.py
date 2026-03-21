from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from nhenn.adapters.clang_format import ClangFormatAdapter
from nhenn.domain.errors import ValidationError
from nhenn.domain.models import ProjectConfig
from nhenn.services.file_selector import collect_source_files


@dataclass
class FormatOptions:
    check: bool = False
    files: list[str] | None = None


class FormatProjectUseCase:
    def __init__(self, formatter: ClangFormatAdapter) -> None:
        self.formatter = formatter

    def execute(self, *, project_root: Path, config: ProjectConfig, options: FormatOptions) -> list[Path]:
        if not config.format_enabled:
            raise ValidationError("format is disabled in nhenn.yaml")
        candidate_paths = options.files or config.format_paths
        files = collect_source_files(project_root, candidate_paths)
        if not files:
            raise ValidationError("no source files found to format")
        result = self.formatter.format_files(files, check=options.check)
        if options.check and result and result.returncode != 0:
            raise ValidationError(
                "format check failed",
                hint="run 'nhenn format' to apply formatting",
                cause=result.stderr or result.stdout,
            )
        return files
