# Training

The first goal is to validate the training environment, not to launch a large run.

1. Check the live model card and exact architecture support.
2. Run a small-model smoke test.
3. Verify tokenizer/chat template and dataset packing.
4. Measure peak GPU memory at the intended context length.
5. Confirm checkpoint save/resume.
6. Only then consider QLoRA on the target checkpoint.

Do not assume 4-bit weights alone determine training memory. Activations, sequence length, optimizer state, attention implementation, and framework overhead matter.
