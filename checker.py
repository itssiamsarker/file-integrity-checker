"""File Integrity Checker: detect changed, new and deleted files using SHA-256."""
import argparse
import hashlib
import json
import sys
from pathlib import Path


def hash_file(path):
    """Return the SHA-256 hash of a file, reading it in chunks."""
    digest = hashlib.sha256()
    with open(path, "rb") as file:
        for chunk in iter(lambda: file.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def scan(folder, skip):
    """Map each file's relative path to its hash, ignoring the baseline file."""
    return {
        path.relative_to(folder).as_posix(): hash_file(path)
        for path in sorted(folder.rglob("*"))
        if path.is_file() and path.resolve() != skip
    }


def compare(old, new):
    """Return the modified, added and deleted file names."""
    return {
        "MODIFIED": sorted(name for name in old.keys() & new.keys() if old[name] != new[name]),
        "ADDED": sorted(new.keys() - old.keys()),
        "DELETED": sorted(old.keys() - new.keys()),
    }


def main():
    parser = argparse.ArgumentParser(description="Check files for changes.")
    parser.add_argument("command", choices=["init", "check"])
    parser.add_argument("folder", type=Path)
    parser.add_argument("-b", "--baseline", type=Path, default=Path("baseline.json"))
    args = parser.parse_args()

    if not args.folder.is_dir():
        parser.error(f"not a folder: {args.folder}")

    current = scan(args.folder, args.baseline.resolve())

    if args.command == "init":
        args.baseline.write_text(json.dumps(current, indent=2), encoding="utf-8")
        print(f"Baseline saved: {len(current)} file(s) -> {args.baseline}")
        return 0

    if not args.baseline.is_file():
        parser.error("baseline not found, run 'init' first")

    changes = compare(json.loads(args.baseline.read_text(encoding="utf-8")), current)
    for label, names in changes.items():
        for name in names:
            print(f"[{label}] {name}")

    if any(changes.values()):
        return 1
    print("No changes detected.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
