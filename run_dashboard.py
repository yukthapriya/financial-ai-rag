#!/usr/bin/env python3
import subprocess
import sys
from pathlib import Path

project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

subprocess.run([
    sys.executable,
    "-m",
    "streamlit",
    "run",
    str(project_root / "ui" / "dashboard.py")
])
