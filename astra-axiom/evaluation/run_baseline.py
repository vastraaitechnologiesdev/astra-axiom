#!/usr/bin/env python3
"""Baseline runner placeholder.

Use the benchmark's official harness and pinned version. This script deliberately
does not invent benchmark scores or silently download large model weights.
"""

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model-id", required=True)
    parser.add_argument("--revision", default="main")
    parser.add_argument("--output", type=Path, default=Path("reports/baseline-metadata.json"))
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    report = {
        "model_id": args.model_id,
        "revision": args.revision,
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "status": "metadata_only",
        "scores": {},
        "note": "Run official benchmark harnesses; do not treat this metadata file as an evaluation result."
    }
    args.output.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"Wrote metadata template: {args.output}")

if __name__ == "__main__":
    main()
