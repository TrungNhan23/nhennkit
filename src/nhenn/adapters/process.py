from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import shutil
import subprocess
from typing import Sequence

from nhenn.domain.errors import ProcessExecutionError, ToolNotFoundError


@dataclass
class ProcessResult:
    returncode: int
    stdout: str
    stderr: str


class ProcessRunner:
    def require_tool(self, name: str) -> str:
        resolved = shutil.which(name)
        if not resolved:
            raise ToolNotFoundError(
                f"required tool not found: {name}",
                hint=f"install {name} and ensure it is available in PATH",
            )
        return resolved

    def run(
        self,
        cmd: Sequence[str],
        *,
        cwd: Path | None = None,
        check: bool = True,
    ) -> ProcessResult:
        try:
            completed = subprocess.run(
                list(cmd),
                cwd=str(cwd) if cwd else None,
                text=True,
                capture_output=True,
                check=False,
            )
        except OSError as exc:
            raise ProcessExecutionError(f"failed to start process: {' '.join(cmd)}", cause=str(exc)) from exc

        result = ProcessResult(
            returncode=completed.returncode,
            stdout=completed.stdout,
            stderr=completed.stderr,
        )
        if check and completed.returncode != 0:
            raise ProcessExecutionError(
                f"command failed: {' '.join(cmd)}",
                cause=result.stderr.strip() or result.stdout.strip() or f"exit code {result.returncode}",
            )
        return result
