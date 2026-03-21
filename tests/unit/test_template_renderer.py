from pathlib import Path

from nhenn.services.template_renderer import validate_project_name


def test_validate_project_name() -> None:
    assert validate_project_name("hello-lib") == "hello-lib"
