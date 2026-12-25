#!/usr/bin/env python3
"""Guarded SFT entry point.

This scaffold intentionally requires an explicit opt-in and valid files. Review
model architecture support and GPU memory before implementing/running a full job.
"""

import argparse
from pathlib import Path

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model-id", required=True)
    parser.add_argument("--train-file", type=Path, required=True)
    parser.add_argument("--validation-file", type=Path, required=True)
    parser.add_argument("--confirm-reviewed-license", action="store_true")
    parser.add_argument("--confirm-hardware-tested", action="store_true")
    args = parser.parse_args()

    if not args.confirm_reviewed_license:
        raise SystemExit("Stop: review the base model license and pass --confirm-reviewed-license.")
    if not args.confirm_hardware_tested:
        raise SystemExit("Stop: run GPU/memory smoke tests and pass --confirm-hardware-tested.")
    for path in (args.train_file, args.validation_file):
        if not path.is_file():
            raise SystemExit(f"Dataset file not found: {path}")

    raise SystemExit(
        "Safety stop: this scaffold does not launch training yet. "
        "Implement the trainer only after validating model architecture, chat template, "
        "dataset format, and GPU memory on a small smoke test."
    )

if __name__ == "__main__":
    main()
