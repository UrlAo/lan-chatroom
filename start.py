"""Open the GUI server and two clients for a local demonstration."""

from pathlib import Path
import subprocess
import sys


def main():
    project = Path(__file__).resolve().parent
    for script in ("gui_server.py", "gui_client.py", "gui_client.py"):
        subprocess.Popen([sys.executable, str(project / script)], cwd=project)


if __name__ == "__main__":
    main()
