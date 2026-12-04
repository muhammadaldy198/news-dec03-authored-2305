#!/usr/bin/env python3
"""Copy the rendered front page to /output/entry.png (stdlib only)."""

import shutil
from pathlib import Path

# The image itself is drawn by draw.py; this entrypoint only publishes it.


def main():
    source = Path(__file__).resolve().parent / "entry.png"
    destination = Path("/output/entry.png")
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)
    print(destination)


if __name__ == "__main__":
    main()
