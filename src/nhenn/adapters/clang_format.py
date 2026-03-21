from __future__ import annotations

from pathlib import Path

from nhenn.adapters.process import ProcessRunner, ProcessResult


class ClangFormatAdapter:
    def __init__(self, runner: ProcessRunner) -> None:
        self.runner = runner

    def format_files(self, files: list[Path], *, check: bool = False) -> ProcessResult | None:
        if not files:
            return None
        self.runner.require_tool("clang-format")
        if check:
            combined_stdout: list[str] = []
            for file_path in files:
                result = self.runner.run(["clang-format", "--dry-run", "--Werror", str(file_path)], check=False)
                combined_stdout.append(result.stdout + result.stderr)
                if result.returncode != 0:
                    return result
            return ProcessResult(returncode=0, stdout="".join(combined_stdout), stderr="")
        self.runner.run(["clang-format", "-i", *[str(path) for path in files]])
        return ProcessResult(returncode=0, stdout="", stderr="")
