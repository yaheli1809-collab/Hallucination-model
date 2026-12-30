"""Runs the whole project end to end: groups, measures, fitting, figures.

Usage: python main.py
"""

import sys
from pathlib import Path

# The project code lives in src/.
sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))


def main():
    raise NotImplementedError


if __name__ == "__main__":
    main()
