# Inference

Candidate serving runtime: vLLM, provided the selected model architecture and checkpoint are supported by the chosen release. Pin exact versions and run load, latency, concurrency, and output-quality tests.

For local CPU/quantized experimentation, evaluate llama.cpp only if the model architecture and conversion path are supported. Do not promise 27B local inference on an 8 GB RAM laptop.
