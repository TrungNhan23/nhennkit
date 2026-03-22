from __future__ import annotations

from dataclasses import dataclass
import sys


@dataclass
class Logger:
    verbose: bool = False
    quiet: bool = False

    def info(self, message: str) -> None:
        if not self.quiet:
            print(f"[Info] {message}")

    def debug(self, message: str) -> None:
        if self.verbose and not self.quiet:
            print(f"[Debug] {message}")

    def warning(self, message: str) -> None:
        if not self.quiet:
            print(f"[Warning] {message}")

    def error(self, message: str) -> None:
        print(f"[Error] {message}", file=sys.stderr)
