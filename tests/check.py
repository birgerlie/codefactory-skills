"""Run with python3 tests/check.py from any directory."""
import os
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

root = Path(__file__).resolve().parents[1]
skill = root / "skills/codefactory"
visited = set()
pending = [skill / "SKILL.md"]
while pending:
    page = pending.pop()
    if page in visited:
        continue
    assert skill in page.parents and page.is_file(), page
    visited.add(page)
    for link in re.findall(r'\]\(([^)]+)\)', page.read_text(encoding="utf-8")):
        pending.append((page.parent / link).resolve())
missing = set(skill.rglob("*.md")) - visited
assert not missing, missing
print(f"Reached {len(visited)} pages")

with TemporaryDirectory(prefix="skill test ") as home:
    def run(*args, success=True):
        result = subprocess.run(
            [root / "install.sh", *args], cwd=home, env=dict(os.environ, HOME=home)
        )
        assert (result.returncode == 0) == success, args

    claude = Path(home) / ".claude/skills/codefactory"
    codex = Path(home) / ".agents/skills/codefactory"
    run("claude")
    assert claude.resolve() == skill and not codex.exists()
    run()
    run()
    assert codex.resolve() == skill
    run("--uninstall", "claude")
    assert not claude.is_symlink() and codex.exists()
    run("--uninstall")
    assert not codex.is_symlink()
    codex.mkdir()
    run(success=False)
    assert not claude.exists() and codex.is_dir()
    codex.rmdir()
    codex.symlink_to("missing")
    run(success=False)
    run("--uninstall")
    assert codex.is_symlink()
    codex.unlink()
    run("codex")
    assert codex.resolve() == skill and not claude.exists()
    run("--uninstall")
    run("unknown", success=False)
