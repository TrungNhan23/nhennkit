from __future__ import annotations

from dataclasses import dataclass
import sys


@dataclass
class Logger:
    verbose: bool = False
    quiet: bool = False

    def info(self, message: str) -> None:
        if not self.quiet:
            print(message)

    def debug(self, message: str) -> None:
        if self.verbose and not self.quiet:
            print(f"[debug] {message}")

    def error(self, message: str) -> None:
        print(message, file=sys.stderr)
