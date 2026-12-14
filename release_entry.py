import os
import sys
from pathlib import Path
from main import main

if __name__ == "__main__":
    root = Path(sys.executable if getattr(sys, "frozen", False) else __file__).resolve().parent
    if len(sys.argv) == 1:
        sys.argv.append("dashboard")
    defaults = {"--laps": "laps.csv", "--stints": "stints.csv", "--model": "parameters.json"}
    for flag, name in defaults.items():
        if not any(a == flag or a.startswith(flag+"=") for a in sys.argv[1:]):
            sys.argv[1:1] = [flag, str(root / name)]
    main()
