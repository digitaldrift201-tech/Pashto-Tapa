#!/usr/bin/env python3
"""Print Pashto folk tapas from data/tapas.json.

Usage:
    python3 tapa.py              # random tapa
    python3 tapa.py --all        # list all tapas
    python3 tapa.py --theme love # random tapa with a theme
"""

import argparse
import json
import random
import sys
from pathlib import Path

DATA_FILE = Path(__file__).parent / "data" / "tapas.json"


def load_tapas():
    with DATA_FILE.open(encoding="utf-8") as f:
        return json.load(f)


def show(tapa):
    print(tapa["pashto"])
    print(tapa["translation"])
    print(f"— {tapa['source']} [{tapa['theme']}]")


def main():
    parser = argparse.ArgumentParser(description="Pashto folk tapa tool")
    parser.add_argument("--all", action="store_true", help="list all tapas")
    parser.add_argument("--theme", help="only tapas with this theme")
    args = parser.parse_args()

    tapas = load_tapas()
    if args.theme:
        tapas = [t for t in tapas if t["theme"] == args.theme]
        if not tapas:
            print(f"No tapas with theme '{args.theme}'.", file=sys.stderr)
            return 1

    if args.all:
        for tapa in tapas:
            show(tapa)
            print()
    else:
        show(random.choice(tapas))
    return 0


if __name__ == "__main__":
    sys.exit(main())
