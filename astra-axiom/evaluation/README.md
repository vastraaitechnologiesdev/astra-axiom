# Evaluation

Keep evaluation datasets outside training data. Record:

- Model ID and immutable revision/commit
- Benchmark name, version and split
- Evaluation harness version and command
- Prompt template and few-shot setting
- Sampling parameters and number of runs
- Tool access (none / retrieval / code execution)
- Raw outputs, aggregate score, and failure analysis

Recommended categories: HumanEval+, MBPP+, LiveCodeBench, SWE-bench Verified, GPQA Diamond, AIME, MATH-500. Confirm benchmark licenses and current protocols before running.
