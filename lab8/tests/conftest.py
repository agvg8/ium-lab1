"""Dodaje folder src/ do ścieżki importów, żeby testy widziały moduły projektu."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
