#!/usr/bin/env python3
"""Materialize the review build tree from a hydrated Thrive v2.0.0 checkout."""

import argparse
import hashlib
from pathlib import Path
import shutil


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("upstream", type=Path, help="Thrive v2.0.0 checkout after git lfs pull")
    parser.add_argument("destination", type=Path, help="New directory for the Android build tree")
    args = parser.parse_args()

    notes = Path(__file__).resolve().parent
    game = notes.parent / "game"
    if args.destination.exists():
        parser.error(f"Choose a new build directory: {args.destination}")

    media_paths = []
    for line in (notes / "upstream-lfs-sha256.txt").read_text().splitlines():
        digest, name = line.split("  ", 1)
        relative = Path(name)
        if relative.is_absolute() or ".." in relative.parts:
            parser.error(f"Invalid asset path in the manifest: {name}")
        source = args.upstream / relative
        if not source.is_file():
            parser.error(f"Missing upstream asset. Run git lfs pull in the v2.0.0 checkout: {name}")
        with source.open("rb") as asset:
            if hashlib.file_digest(asset, "sha256").hexdigest() != digest:
                parser.error(f"Upstream asset differs from the validation fixture: {name}")
        media_paths.append(relative)

    shutil.copytree(game, args.destination)
    for relative in media_paths:
        target = args.destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(args.upstream / relative, target)
    print(f"Prepared {args.destination} with {len(media_paths)} verified upstream assets.")


if __name__ == "__main__":
    main()
