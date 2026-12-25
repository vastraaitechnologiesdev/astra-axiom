#!/usr/bin/env python3
import importlib.util
import platform
import sys

PACKAGES = ["torch", "transformers", "datasets", "peft", "trl", "accelerate", "yaml", "psutil"]

print("Astra Axiom environment report")
print("=" * 32)
print("Python:", sys.version.replace("\n", " "))
print("Platform:", platform.platform())
for package in PACKAGES:
    print(f"{package}: {'installed' if importlib.util.find_spec(package) else 'not installed'}")

try:
    import psutil
    print("System RAM (GB):", round(psutil.virtual_memory().total / (1024**3), 2))
except Exception as exc:
    print("RAM check unavailable:", exc)

try:
    import torch
    print("PyTorch:", torch.__version__)
    print("CUDA available:", torch.cuda.is_available())
except Exception:
    print("PyTorch details unavailable. Install a build matching your CUDA runtime.")
