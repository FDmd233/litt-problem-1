#!/usr/bin/env python3
"""Check SHA256SUMS and, in a Git checkout, its tracked-file coverage."""

import argparse
from hashlib import sha256
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "SHA256SUMS"


def tracked_paths():
    if not (ROOT / ".git").exists():
        return None
    out = subprocess.run(
        ["git", "ls-files", "-z"], cwd=ROOT, check=True, capture_output=True
    ).stdout
    return {
        "./" + str(Path(raw.decode("utf-8")))
        for raw in out.split(b"\0")
        if raw and raw != b"SHA256SUMS"
    }


def digest(name):
    return sha256((ROOT / name).read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    tracked = tracked_paths()
    if args.write:
        if tracked is None:
            parser.error("--write requires a Git checkout; stage added files first")
        MANIFEST.write_text(
            "".join(f"{digest(name)}  {name}\n" for name in sorted(tracked)),
            encoding="utf-8",
        )
        return 0

    failures = []
    listed = set()
    for line in MANIFEST.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        expected, _, name = line.partition("  ")
        rel = Path(name)
        if (
            len(expected) != 64
            or any(c not in "0123456789abcdef" for c in expected)
            or len(rel.parts) == 0
            or ".." in rel.parts
            or name != "./" + str(rel)
            or rel.is_absolute()
            or name == "./SHA256SUMS"
        ):
            failures.append(f"invalid checksum record: {line!r}")
        elif name in listed:
            failures.append(f"duplicate checksum record: {name}")
        else:
            listed.add(name)
            if not (ROOT / name).is_file():
                failures.append(f"missing: {name}")
            elif digest(name) != expected:
                failures.append(f"hash mismatch: {name}")
    if not listed:
        failures.append("no SHA-256 records found")
    if tracked is not None:
        failures.extend(f"unlisted tracked file: {name}" for name in sorted(tracked - listed))
        failures.extend(f"listed but not tracked: {name}" for name in sorted(listed - tracked))
    if failures:
        print("\n".join(failures), file=sys.stderr)
        return 1
    print(f"SHA-256 manifest: {len(listed)} files verified")
    return 0


if __name__ == "__main__":
    sys.exit(main())
