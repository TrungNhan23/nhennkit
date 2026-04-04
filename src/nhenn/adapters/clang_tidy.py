from __future__ import annotations

from pathlib import Path

from nhenn.adapters.process import ProcessRunner, ProcessResult


class ClangTidyAdapter:
    def __init__(self, runner: ProcessRunner) -> None:
        self.runner = runner

    def static_code_check(self, files: list[Path], *, check: bool = False) -> ProcessResult | None:
        if not files:
            return None
        self.runner.require_tool("clang-tidy")
        if check:
            combined_stdout: list[str] = []
            for file_path in files:
                result = self.runner.run(["clang-tidy", "--checks=all-files", str(file_path)], check=False)
                stdout = result.stdout if result.stdout is not None else ""
                stderr = result.stderr if result.stderr is not None else ""
                combined_stdout.append(stdout + stderr)
                if result.returncode != 0:
                    return result
            return ProcessResult(returncode=0, stdout="".join(combined_stdout), stderr="")
        self.runner.run(["clang-tidy", "--checks=all-files", "-fix", *[str(path) for path in files]])
        return ProcessResult(returncode=0, stdout="", stderr="")
