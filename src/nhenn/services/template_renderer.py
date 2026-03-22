from __future__ import annotations

from pathlib import Path
import shutil

from nhenn.domain.errors import ValidationError


PLACEHOLDER = "__PROJECT_NAME__"


def validate_project_name(name: str) -> str:
    allowed = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_-")
    if (
        not name
        or any(ch not in allowed for ch in name.lower())
        or " " in name
        or not name[0].isalpha()
    ):
        raise ValidationError(
            f'invalid project name "{name}"',
            hint="must start with a letter; use lowercase letters, numbers, '-' or '_'",
        )

    return name


def render_template(template_dir: Path, destination: Path, project_name: str) -> None:
    if destination.exists() and any(destination.iterdir()):
        raise ValidationError(
            f"destination already exists and is not empty: {destination}",
            hint="choose another directory or remove existing files",
        )
    destination.mkdir(parents=True, exist_ok=True)

    for src in template_dir.rglob("*"):
        relative = src.relative_to(template_dir)
        rendered_parts = [part.replace(PLACEHOLDER, project_name) for part in relative.parts]
        target = destination.joinpath(*rendered_parts)
        if src.is_dir():
            target.mkdir(parents=True, exist_ok=True)
            continue
        content = src.read_text(encoding="utf-8")
        content = content.replace(PLACEHOLDER, project_name)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")


def template_path(base_dir: Path, template_name: str, project_type: str) -> Path:
    resolved = base_dir / f"{template_name}-{project_type}"
    if not resolved.exists():
        raise ValidationError(
            f"template not found: {template_name}-{project_type}",
            hint="use an existing template name",
        )
    return resolved
