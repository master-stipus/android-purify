import os
import stat
from pathlib import Path

module_dir = Path(__file__).resolve().parent
script_path = module_dir / "purify.py"

data = f"""
[Desktop Entry]
Type=Application
Name=Android PURIFY
Exec=bash -ic "idle -t {module_dir.name} -r '{script_path}'"
#Icon=
Terminal=false
"""

shortcut_path = Path.home() / "Desktop" / f"{module_dir.name}.desktop"
shortcut_path.write_text(data.strip(), encoding="utf-8")

# Make shortcut file executable
current_permissions = os.stat(shortcut_path).st_mode
os.chmod(
    shortcut_path, current_permissions | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH
)
