#!/usr/bin/env python3
import argparse
import json
from pathlib import Path

def validate(path: Path):
    total = valid = 0
    errors = []
    with path.open("r", encoding="utf-8") as handle:
        for line_no, line in enumerate(handle, 1):
            if not line.strip():
                continue
            total += 1
            try:
                item = json.loads(line)
                messages = item.get("messages")
                if not isinstance(messages, list) or not messages:
                    raise ValueError("'messages' must be a non-empty list")
                for message in messages:
                    if not isinstance(message, dict):
                        raise ValueError("each message must be an object")
                    if message.get("role") not in {"system", "user", "assistant", "tool"}:
                        raise ValueError("unsupported or missing role")
                    if not isinstance(message.get("content"), str):
                        raise ValueError("message content must be a string")
                valid += 1
            except Exception as exc:
                errors.append({"line": line_no, "error": str(exc)})
    return {"file": str(path), "total": total, "valid": valid,
            "invalid": total - valid, "errors": errors[:50]}

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, type=Path)
    args = parser.parse_args()
    result = validate(args.input)
    print(json.dumps(result, indent=2))
    raise SystemExit(1 if result["invalid"] else 0)
