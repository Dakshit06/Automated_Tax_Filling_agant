"""Tax Filing AI Agent Backend Application."""

from pathlib import Path
import sys

# Ensure repo root is on sys.path for top-level packages (e.g., agents)
REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
	sys.path.insert(0, str(REPO_ROOT))

__version__ = "1.0.0"
__author__ = "Tax Filing AI Team"

# This file makes the app directory a Python package
