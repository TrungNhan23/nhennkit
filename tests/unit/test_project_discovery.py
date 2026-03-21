from pathlib import Path

from nhenn.services.project_discovery import find_project_root


def test_find_project_root_from_nested_dir(tmp_path: Path) -> None:
    root = tmp_path / "demo"
    nested = root / "src" / "module"
    nested.mkdir(parents=True)
    (root / "nhenn.yaml").write_text(
        "version: 1\nproject:\n  name: demo\n  type: lib\n  language: cpp\n",
        encoding="utf-8",
    )

    project = find_project_root(nested)

    assert project.root == root
