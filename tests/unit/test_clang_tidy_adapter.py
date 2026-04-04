from pathlib import Path
from nhenn.adapters.clang_tidy import ClangTidyAdapter
from nhenn.adapters.process import ProcessRunner
import tempfile

class DummyRunner(ProcessRunner):
    def __init__(self):
        self.commands = []
    def require_tool(self, name: str) -> str:
        self.commands.append(("require_tool", name))
        return name
    def run(self, cmd, **kwargs):
        self.commands.append(("run", cmd))
        class Result:
            returncode = 0
            stdout = "ok"
            stderr = ""
        return Result()

def test_static_code_check_success():
    runner = DummyRunner()
    adapter = ClangTidyAdapter(runner)
    with tempfile.TemporaryDirectory() as tmpdir:
        file = Path(tmpdir) / "main.cpp"
        file.write_text("int main() { return 0; }\n")
        result = adapter.static_code_check([file], check=True)
        assert result.returncode == 0
        assert "ok" in result.stdout

def test_static_code_check_no_files():
    runner = DummyRunner()
    adapter = ClangTidyAdapter(runner)
    result = adapter.static_code_check([], check=True)
    assert result is None
