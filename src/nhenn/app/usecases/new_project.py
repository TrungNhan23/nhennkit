from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from nhenn.services.template_renderer import render_template, template_path, validate_project_name
from nhenn.app.usecases.option import Options

@dataclass
class NewProjectOptions(Options):
    name: str
    project_type: str = "app"
    template: str = "default"
    directory: Path | None = None


class NewProjectUseCase:
    def __init__(self, templates_root: Path) -> None:
        self.templates_root = templates_root

    def execute(self, options: NewProjectOptions) -> Path:
        name = validate_project_name(options.name)
        destination = ((options.directory or Path.cwd()) / name).resolve()
        selected_template = template_path(self.templates_root, options.template, options.project_type)
        render_template(selected_template, destination, name)
        return destination
