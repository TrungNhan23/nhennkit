from __future__ import annotations

from pathlib import Path

SUPPORTED_EXTENSIONS = {".c", ".cc", ".cpp", ".cxx", ".h", ".hh", ".hpp", ".hxx"}
IGNORED_DIR_NAMES = {"build", ".git", ".nhenn"}


def collect_source_files(project_root: Path, paths: list[str]) -> list[Path]:
    files: list[Path] = []
    for rel in paths:
        base = project_root / rel
        if not base.exists():
            continue
        if base.is_file() and base.suffix in SUPPORTED_EXTENSIONS:
            files.append(base)
            continue
        for candidate in base.rglob("*"):
            if candidate.is_dir() and candidate.name in IGNORED_DIR_NAMES:
                continue
            if candidate.is_file() and candidate.suffix in SUPPORTED_EXTENSIONS:
                if any(part in IGNORED_DIR_NAMES for part in candidate.parts):
                    continue
                files.append(candidate)
    return sorted(set(files))
