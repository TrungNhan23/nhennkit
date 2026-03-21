from __future__ import annotations

from pathlib import Path

from nhenn.adapters.process import ProcessRunner
from nhenn.domain.models import ProjectConfig


class CMakeAdapter:
    def __init__(self, runner: ProcessRunner) -> None:
        self.runner = runner

    def configure(self, *, project_root: Path, build_dir: Path, config: ProjectConfig) -> None:
        self.runner.require_tool("cmake")
        build_dir.mkdir(parents=True, exist_ok=True)
        cmd = ["cmake", "-S", str(project_root), "-B", str(build_dir)]
        if config.build_generator:
            cmd.extend(["-G", config.build_generator])
        if config.build_profile.lower() == "release":
            cmd.append("-DCMAKE_BUILD_TYPE=Release")
        else:
            cmd.append("-DCMAKE_BUILD_TYPE=Debug")
        self.runner.run(cmd, cwd=project_root)

    def build(self, *, project_root: Path, build_dir: Path, jobs: int | None = None) -> None:
        self.runner.require_tool("cmake")
        cmd = ["cmake", "--build", str(build_dir)]
        if jobs:
            cmd.extend(["--parallel", str(jobs)])
        self.runner.run(cmd, cwd=project_root)
