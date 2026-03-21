from __future__ import annotations

from pathlib import Path

from nhenn.adapters.process import ProcessRunner, ProcessResult


class CTestAdapter:
    def __init__(self, runner: ProcessRunner) -> None:
        self.runner = runner

    def run(self, *, project_root: Path, build_dir: Path, verbose: bool = False) -> ProcessResult:
        self.runner.require_tool("ctest")
        cmd = ["ctest", "--test-dir", str(build_dir), "--output-on-failure"]
        if verbose:
            cmd.append("--verbose")
        return self.runner.run(cmd, cwd=project_root)
