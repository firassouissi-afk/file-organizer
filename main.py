"""Organize a folder into extension-based subfolders."""

from __future__ import annotations

import argparse
import shutil
import time
from pathlib import Path


def category(path: Path) -> str:
    """Return a folder name based on a file's suffix."""
    return path.suffix.lower().lstrip(".") or "no-extension"


def plan_moves(folder: Path) -> list[tuple[Path, Path]]:
    """Plan moves for immediate files, avoiding destination collisions."""
    plans = []
    for source in sorted(folder.iterdir()):
        if not source.is_file():
            continue
        destination_dir = folder / category(source)
        destination = destination_dir / source.name
        counter = 1
        while destination.exists() or any(target == destination for _, target in plans):
            destination = destination_dir / f"{source.stem}_{counter}{source.suffix}"
            counter += 1
        plans.append((source, destination))
    return plans


def organize(folder: Path, execute: bool = False) -> list[tuple[Path, Path]]:
    """Print a plan and optionally perform the moves."""
    if not folder.is_dir():
        raise ValueError(f"Not a directory: {folder}")
    plans = plan_moves(folder)
    for source, destination in plans:
        print(f"{source.name} -> {destination.parent.name}/{destination.name}")
        if execute:
            destination.parent.mkdir(exist_ok=True)
            shutil.move(str(source), str(destination))
    return plans


def main() -> None:
    """Run the organizer CLI."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--execute", action="store_true", help="perform moves (default is preview)")
    parser.add_argument("--watch", action="store_true", help="repeat preview every 5 seconds")
    args = parser.parse_args()
    try:
        while True:
            organize(args.folder, execute=args.execute)
            if not args.watch:
                break
            time.sleep(5)
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
