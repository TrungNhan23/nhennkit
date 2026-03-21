from __future__ import annotations


class NhennError(Exception):
    """Base user-facing exception."""

    exit_code = 1

    def __init__(self, message: str, *, hint: str | None = None, cause: str | None = None) -> None:
        super().__init__(message)
        self.message = message
        self.hint = hint
        self.cause = cause


class ValidationError(NhennError):
    exit_code = 2


class ConfigError(NhennError):
    exit_code = 3


class ToolNotFoundError(NhennError):
    exit_code = 4


class ProcessExecutionError(NhennError):
    exit_code = 5


class ProjectNotFoundError(NhennError):
    exit_code = 6
