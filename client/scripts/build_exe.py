"""Build OPERON.exe – run once, produces dist\\OPERON.exe (or Desktop\\OPERON.exe)."""
import os
import shutil
import subprocess
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
CLIENT_DIR  = SCRIPTS_DIR.parent
REPO_ROOT   = CLIENT_DIR.parent
VENV_DIR    = REPO_ROOT / ".venv" if (REPO_ROOT / ".venv").exists() else CLIENT_DIR / ".venv"
VENV_PIP    = str(VENV_DIR / "Scripts" / "pip.exe")
VENV_PY     = str(VENV_DIR / "Scripts" / "python.exe")
ICON_PNG    = str(SCRIPTS_DIR / "operon_icon.png")
ICON_ICO    = str(SCRIPTS_DIR / "operon.ico")
LAUNCHER    = str(SCRIPTS_DIR / "operon_launcher.py")
OUT_DIR     = str(REPO_ROOT / "dist")
BUILD_DIR   = str(SCRIPTS_DIR)

# 1. Convert PNG -> ICO using Pillow
print("[build] Converting icon PNG -> ICO ...")
from PIL import Image, ImageOps
img = Image.open(ICON_PNG).convert("RGBA")
img = ImageOps.pad(img, (256, 256), color=(0, 0, 0, 0), method=Image.LANCZOS)
img.save(ICON_ICO, format="ICO", sizes=[(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)])
print(f"[build] Icon saved: {ICON_ICO}")

# 2. Install PyInstaller
print("[build] Installing PyInstaller ...")
subprocess.run([VENV_PIP, "install", "--quiet", "pyinstaller"], check=True)

# 3. Build EXE
print("[build] Building OPERON.exe ...")
subprocess.run([
    VENV_PY, "-m", "PyInstaller",
    "--onefile",
    "--console",
    f"--icon={ICON_ICO}",
    "--name=OPERON",
    f"--distpath={OUT_DIR}",
    f"--workpath={os.path.join(BUILD_DIR, 'build_tmp')}",
    f"--specpath={os.path.join(BUILD_DIR, 'build_tmp')}",
    LAUNCHER,
], cwd=BUILD_DIR, check=True)

# 4. Cleanup
build_tmp = os.path.join(BUILD_DIR, "build_tmp")
if os.path.isdir(build_tmp):
    shutil.rmtree(build_tmp, ignore_errors=True)
print(f"\n[build] Done! OPERON.exe is in {OUT_DIR}")
