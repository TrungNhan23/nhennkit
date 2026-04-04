import shutil
import subprocess
import tempfile
from pathlib import Path

import pytest


def test_clang_tidy_smoke():
    if shutil.which("clang-tidy") is None:
        pytest.skip("clang-tidy is not installed")

    with tempfile.TemporaryDirectory() as tmpdir:
        file = Path(tmpdir) / "main.cpp"
        file.write_text("int main() { return 0; }\n")

        result = subprocess.run(
            ["clang-tidy", str(file), "--checks=clang-analyzer-*"],
            capture_output=True,
            text=True,
        )

        assert result.returncode in (0, 1)
        assert "Error while trying to load a compilation database" in result.stderr or result.stderr == ""