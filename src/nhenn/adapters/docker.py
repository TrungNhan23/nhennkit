from __future__ import annotations
from pathlib import Path

from nhenn.adapters.process import ProcessRunner, ProcessResult


class DockerAdapter:
    def __init__(self, runner: ProcessRunner) -> None:
        self.runner = runner

    def run(self, *, project_root: Path, image: Path) -> ProcessResult:
        self.runner.require_tool("docker")
        cmd = ["docker", "run", str(image)] #TODO: add more options here, e.g. mounting the project root as a volume

        return self.runner.run(cmd, cwd=project_root)
