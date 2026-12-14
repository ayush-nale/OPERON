"""OPERON Desktop Launcher – compiled to .exe via PyInstaller.

Launches dev_all.ps1 in a visible console window with the correct
working directory and backend URL.
"""
import os
import subprocess
import sys

SCRIPT_REL = os.path.join("client", "scripts", "dev_all.ps1")
BACKEND = "ws://127.0.0.1:7860"


def get_exe_dir() -> str:
    """Return the directory where the EXE (or .py) lives."""
    if getattr(sys, "frozen", False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))


def get_repo_path() -> str:
    """Detect or prompt for the OPERON repo path."""
    # Auto-detect when running from inside the repo (client/scripts/...)
    candidate = os.path.abspath(os.path.join(get_exe_dir(), "..", ".."))
    if os.path.isfile(os.path.join(candidate, SCRIPT_REL)):
        return candidate

    config = os.path.join(get_exe_dir(), "operon_path.txt")
    if os.path.isfile(config):
        with open(config, "r", encoding="utf-8") as f:
            path = f.read().strip()
        if os.path.isfile(os.path.join(path, SCRIPT_REL)):
            return path
        print(f"  [!] Saved path no longer valid: {path}")

    print("  First-time setup: enter the path to your OPERON folder.")
    print()
    while True:
        path = input("  Path: ").strip().strip('"')
        if os.path.isfile(os.path.join(path, SCRIPT_REL)):
            with open(config, "w", encoding="utf-8") as f:
                f.write(path)
            print(f"  [✓] Path saved to {config}")
            return path
        print(f"  [✗] Could not find dev_all.ps1 in '{path}'. Try again.")


def main():
    print()
    print("   ██████╗ ██████╗ ███████╗██████╗  ██████╗ ███╗   ██╗")
    print("  ██╔═══██╗██╔══██╗██╔════╝██╔══██╗██╔═══██╗████╗  ██║")
    print("  ██║   ██║██████╔╝█████╗  ██████╔╝██║   ██║██╔██╗ ██║")
    print("  ██║   ██║██╔═══╝ ██╔══╝  ██╔══██╗██║   ██║██║╚██╗██║")
    print("  ╚██████╔╝██║     ███████╗██║  ██║╚██████╔╝██║ ╚████║")
    print("   ╚═════╝ ╚═╝     ╚══════╝╚═╝  ╚═╝ ╚═════╝ ╚═╝  ╚═══╝")
    print()

    repo = get_repo_path()
    client_dir = os.path.join(repo, "client")
    script = os.path.join(repo, SCRIPT_REL)

    print(f"  Repo:    {repo}")
    print(f"  Backend: {BACKEND}")
    print()

    try:
        subprocess.run(
            [
                "powershell",
                "-ExecutionPolicy", "Bypass",
                "-File", script,
                "-Backend", BACKEND,
            ],
            cwd=client_dir,
        )
    except KeyboardInterrupt:
        print("\n  [OPERON] Stopped by user.")
    except Exception as e:
        print(f"\n  [OPERON] Error: {e}")

    print()
    input("  OPERON executor stopped. Press Enter to close...")


if __name__ == "__main__":
    main()
