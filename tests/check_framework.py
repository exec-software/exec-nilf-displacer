#!/usr/bin/env python3
"""Check the pinned framework and its source units before building the SDK."""
import argparse
from pathlib import Path
import subprocess


def check(framework: Path, expected: str) -> None:
    def git(*args):
        return subprocess.check_output(["git", *args], cwd=framework, text=True)

    if git("rev-parse", "HEAD").strip() != expected:
        raise SystemExit("The framework checkout differs from framework-revision.txt.")
    # Keep the leading status marker. No entries is valid for older pins.
    units = git("submodule", "status", "--recursive").splitlines()
    if any(not line.startswith(" ") for line in units):
        raise SystemExit("The framework has missing, mismatched or conflicted source units.")
    for path in ("scripts/build-sdk.sh", "nilcompiler/CMakeLists.txt", "nilstd/src"):
        if not (framework / path).exists():
            raise SystemExit(f"Missing framework input: {path}")
    print(f"Verified framework {expected} with {len(units)} source units.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("framework", type=Path)
    pin = Path(__file__).resolve().parents[1] / "framework-revision.txt"
    check(parser.parse_args().framework, pin.read_text().strip())
