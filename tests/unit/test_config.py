from pathlib import Path

from nhenn.domain.config import load_config


def test_load_config(tmp_path: Path) -> None:
    config_path = tmp_path / "nhenn.yaml"
    config_path.write_text(
        """
version: 1
project:
  name: hello
  type: lib
  language: cpp
""".strip(),
        encoding="utf-8",
    )

    config = load_config(config_path)

    assert config.name == "hello"
    assert config.project_type == "lib"
    assert config.build_dir == ".nhenn/build/default"
