#!/usr/bin/env python3
"""Run all offline checks without building output or enabling services."""
from pathlib import Path
import shutil
import subprocess
import sys

# Inspect the result explicitly: older supported unittest CLIs return success
# for an empty suite. Keep discovery and execution together in one subprocess.
PYTHON_TESTS = """import sys
import unittest
result = unittest.main(module=None, argv=['unittest', 'discover', '-s', 'tests'],
                       exit=False).result
if result.testsRun == 0:
    print('Verification failed: no Python tests were run.', file=sys.stderr)
sys.exit(0 if result.testsRun and result.wasSuccessful() else 1)
"""

def main():
    root = Path(__file__).resolve().parents[1]
    node = shutil.which("node")
    if node is None:
        print("Verification requires Node.js 18 or newer for payment-preparation tests.", file=sys.stderr)
        return 1
    commands = (
        [sys.executable, str(root / "scripts/check_site.py")],
        [sys.executable, str(root / "scripts/check_media.py")],
        [sys.executable, "-c", PYTHON_TESTS],
        [node, "--test", "tests/payment-calculator.test.mjs"],
    )
    for command in commands:
        result = subprocess.run(command, cwd=root, check=False)
        if result.returncode:
            return result.returncode
    print("All offline checks passed. No deployment, intake or payments enabled.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
