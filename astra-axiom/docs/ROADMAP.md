# Astra Axiom roadmap

## M0 — Repository and environment
- [x] Initial repository scaffold
- [x] Configuration templates
- [x] Environment and GPU inspection scripts
- [ ] Verify base model card and license
- [ ] Record software and hardware versions

## M1 — Baseline
- [ ] Download model only after license and storage review
- [ ] Validate tokenizer and chat template
- [ ] Run coding and reasoning baseline suites
- [ ] Save exact commands, versions, seeds, and raw outputs

## M2 — Data
- [ ] Add license-reviewed dataset manifests
- [ ] Implement deduplication and filtering
- [ ] Build train/validation split
- [ ] Check evaluation contamination

## M3 — Training feasibility
- [ ] Validate SFT pipeline on a small model
- [ ] Measure GPU peak VRAM
- [ ] Test checkpoint save/resume
- [ ] Attempt target-model QLoRA only if hardware supports it

## M4 — Post-training
- [ ] SFT experiment
- [ ] Compare against baseline
- [ ] DPO experiment if preference data is available
- [ ] GRPO experiment if verifiable reward functions are available

## M5 — Release
- [ ] Independent evaluation
- [ ] Regression and safety testing
- [ ] Model card and provenance report
- [ ] Quantized artifact compatibility tests
- [ ] Deployment and monitoring documentation

## Performance ambition

80%+ on selected benchmarks is a target, not an achieved result or guarantee. Each score must name the benchmark version, split, prompting protocol, sample count, decoding settings, tool access, and evaluation harness version.
