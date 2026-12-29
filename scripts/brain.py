#!/usr/bin/env python3
"""Runs the brain command of the plugin on this vault. `brain.py sync` keeps this file current; nothing to edit here.

The plugin is looked for in this order: BRAIN_ENGINE, `engine` in brain.toml, then where Claude Code, Codex and
Hermes put an installed plugin.
"""
import os
import re
import subprocess
import sys
from pathlib import Path

PLUGIN = "ganjnameh"
VAULT = Path(__file__).resolve().parent.parent


def newest_first(folders):
    """By version number. The time of a folder misleads: Claude Code marks the old version after it has installed the new one."""
    return sorted(folders, key=lambda path: ([int(part) for part in path.name.split(".")] if re.fullmatch(r"\d+(\.\d+)+", path.name) else [],
                                             path.stat().st_mtime), reverse=True)


def engines():
    if os.environ.get("BRAIN_ENGINE"):
        yield Path(os.environ["BRAIN_ENGINE"]).expanduser()
    config = VAULT / "brain.toml"
    named = re.search(r'(?m)^engine\s*=\s*"([^"]+)"', config.read_text(encoding="utf-8")) if config.exists() else None
    if named:
        yield VAULT / Path(named.group(1)).expanduser()
    for place in (f".claude/plugins/cache/*/{PLUGIN}/*", f".codex/plugins/cache/*/{PLUGIN}/*",
                  f".hermes/plugins/{PLUGIN}", PLUGIN):
        yield from newest_first(Path.home().glob(place))


for engine in engines():
    if (engine / "scripts" / "board.py").is_file():
        sys.exit(subprocess.run([sys.executable, str(engine / "scripts" / "brain.py"), *sys.argv[1:]],
                                env={**os.environ, "BRAIN_VAULT": str(VAULT)}).returncode)
if (VAULT / "plugin").is_dir() and (VAULT / ".gitmodules").exists():
    sys.exit("error: the plugin folder is empty. Run: git submodule update --init")
sys.exit(f"error: the {PLUGIN} plugin was not found. Install it, or write its folder as `engine = \"…\"` in brain.toml")
