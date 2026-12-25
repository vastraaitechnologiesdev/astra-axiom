# Astra Axiom architecture

## Scope

Astra Axiom is a single unified language model specializing in coding and reasoning. Coding/reasoning are training and evaluation domains, not separate neural networks in this initial design.

## Logical pipeline

1. User prompt and conversation template
2. Base model tokenizer and backbone
3. Shared model generation
4. Optional external tools: retrieval, repository context, and isolated code execution
5. Output validation and response

External tools must be evaluated separately from raw-model capability.

## Training stages

- Baseline: evaluate the untouched base checkpoint.
- SFT: supervised instruction tuning with curated examples.
- Preference optimization: DPO only if high-quality preference pairs exist.
- RL: GRPO only for tasks with reliable, verifiable reward functions.
- Release: merge adapter only after regression testing; quantize with a supported method.

## Initial candidate

Qwen/Qwen3.5-27B is a candidate, not a locked dependency. Verify the live model card, license, model architecture, tokenizer/chat template, Transformers support, and GPU requirements before use.

## Deployment

A model-serving process (for example, a compatible vLLM build) hosts inference. A Cloudflare Worker may act as an API gateway, but it does not host the model weights or provide GPU inference.
