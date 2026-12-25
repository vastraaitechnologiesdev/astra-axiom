#!/usr/bin/env python3
import json
import shutil
import subprocess

report = {"nvidia_smi": shutil.which("nvidia-smi"), "gpus": []}
if report["nvidia_smi"]:
    try:
        output = subprocess.check_output(
            ["nvidia-smi", "--query-gpu=name,memory.total,memory.free,driver_version",
             "--format=csv,noheader,nounits"],
            text=True, stderr=subprocess.STDOUT, timeout=15
        )
        for line in output.strip().splitlines():
            parts = [p.strip() for p in line.split(",")]
            if len(parts) == 4:
                report["gpus"].append({
                    "name": parts[0],
                    "memory_total_mb": int(parts[1]),
                    "memory_free_mb": int(parts[2]),
                    "driver_version": parts[3],
                })
    except Exception as exc:
        report["error"] = str(exc)
else:
    report["message"] = "nvidia-smi not found; this runtime may have no NVIDIA GPU."

print(json.dumps(report, indent=2))
