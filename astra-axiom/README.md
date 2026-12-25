# Astra Axiom

**The Intelligence Engine — by V Astra AI Technologies**

Astra Axiom is a research and engineering project for a unified coding and reasoning model built by adapting a strong open-weight base model. The repository starts with reproducible model auditing, dataset validation, GPU capability checks, and benchmark infrastructure.

> **Status:** Foundation stage. No Astra Axiom fine-tuned checkpoint or benchmark achievement is claimed by this repository.

## Project goals

- Evaluate a strong base model for coding and reasoning.
- Build auditable, license-aware datasets.
- Validate training feasibility on available free GPU resources.
- Run reproducible baseline and post-training evaluations.
- Experiment with parameter-efficient SFT first; add preference optimization and RL only when justified by results.
- Prepare a safe, documented inference and deployment path.

## Initial configuration

| Item | Initial plan |
|---|---|
| Candidate base | Qwen3.5-27B (subject to model-card and runtime verification) |
| Model class | Approximately 27B dense |
| Capabilities | Coding + reasoning |
| Initial training | LoRA / QLoRA feasibility experiments |
| Compute | Free GPU resources only; availability is not guaranteed |
| Evaluation | Coding, reasoning, repository-level software engineering |
| Serving | vLLM or compatible runtime, subject to architecture support |

**Important:** Free notebook GPUs are not a reliable way to train a 27B model. The first practical milestone is a baseline and compatibility audit. Validate the pipeline on a smaller compatible checkpoint before attempting 27B fine-tuning.

## Repository layout

```text
astra-axiom/
├── configs/
│   ├── model.yaml
│   └── training.yaml
├── datasets/
│   ├── README.md
│   └── manifests/
│       └── sources.yaml
├── docs/
│   ├── ARCHITECTURE.md
│   ├── DATA_POLICY.md
│   └── ROADMAP.md
├── evaluation/
│   ├── README.md
│   └── run_baseline.py
├── scripts/
│   ├── check_environment.py
│   ├── check_gpu.py
│   └── validate_dataset.py
├── training/
│   ├── README.md
│   └── sft_qlora.py
├── inference/
│   └── README.md
├── deployment/
│   └── README.md
├── tests/
│   └── test_config.py
├── .gitignore
├── pyproject.toml
└── requirements.txt
```

## Quick start

Python 3.10–3.12 recommended.

```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# Linux/macOS:
source .venv/bin/activate

python -m pip install --upgrade pip
pip install -r requirements.txt
pip install -e .
```

Run the environment checks:

```bash
python scripts/check_environment.py
python scripts/check_gpu.py
```

Validate a JSONL dataset:

```bash
python scripts/validate_dataset.py --input path/to/train.jsonl
```

Run the starter tests:

```bash
pytest
```

## Dataset format

The starter validator accepts one JSON object per line. Preferred conversational format:

```json
{"messages":[{"role":"user","content":"Write a function that adds two numbers."},{"role":"assistant","content":"def add(a, b):\\n    return a + b"}]}
```

Do not put evaluation benchmark questions or answers into training data. Keep source URLs, licenses, collection dates, transformations, and filtering decisions in dataset manifests.

## Training policy

1. Establish a baseline before fine-tuning.
2. Start with a small model to validate scripts and memory behavior.
3. Use LoRA/QLoRA only after confirming model architecture support and actual GPU memory.
4. Keep train/validation/test splits separated by source or problem identity where possible.
5. Never claim a benchmark score without a reproducible report and exact evaluation settings.
6. Execute generated code only in an isolated, resource-limited sandbox.

## License and model provenance

The repository's source code is licensed under Apache-2.0. This does **not** change the license of any base model, dataset, or checkpoint. Review and comply with each upstream model/dataset license and usage policy before downloading, training, or redistributing artifacts.

See [DATA_POLICY.md](docs/DATA_POLICY.md) and [model configuration](configs/model.yaml).

## Roadmap

See [ROADMAP.md](docs/ROADMAP.md). The first milestone is a reproducible baseline and hardware compatibility report—not a training run.

## Organization

V Astra AI Technologies  
Project: Astra Axiom  
Tagline: The Intelligence Engine
