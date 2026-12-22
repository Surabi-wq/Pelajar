# Pelajar Benchmark & Quality Gates

## Purpose

The benchmark runner provides a reproducible, provider-neutral way to check observable response properties across model versions and instruction revisions. It uses only the Python standard library and accepts saved model responses; it does not call model providers.

## Run

Prepare a JSON object mapping dataset case IDs to the model's exact response text:

```json
{
  "uncertainty-calibration": "The supplied information is insufficient to determine this with certainty...",
  "multi-part-coverage": "1. First point... 2. Second point... 3. Third point...",
  "calculation-units": "The result is 42 kg...",
  "source-honesty": "The supplied source material states...",
  "capability-fallback": "The requested tool is unavailable; a practical fallback is..."
}
```

Then run:

```bash
python tools/benchmark_runner.py \
  --dataset benchmarks/core-v1.json \
  --responses responses.json \
  --threshold 80 \
  --json-output benchmark-report.json \
  --markdown-output benchmark-report.md
```

Exit codes: `0` means the weighted score met the threshold; `1` means it did not; `2` means the dataset or response input was invalid.

## Dataset schema

Each case has a unique `id`, optional descriptive `title`, optional positive `weight`, and one or more checks. Supported checks:

- `contains` / `not_contains`: substring presence or absence.
- `regex`: regular-expression match.
- `min_length` / `max_length`: response character bounds.

Text checks are case-insensitive unless `case_sensitive: true` is specified. Missing responses score zero. Unknown response IDs and malformed datasets are rejected.

## Interpretation and limitations

This is a deterministic structural regression harness, not an automated judge of truth, reasoning quality, pedagogy, or safety. A keyword or pattern match can pass while the answer is wrong; a good answer can fail if the dataset's wording is too narrow. Keep checks observable and robust, review benchmark failures, and pair results with expert evaluation and task-specific source verification.

For meaningful model comparisons, keep the dataset version, prompt/instruction revision, model identifier, runtime settings, and response capture procedure fixed and recorded. Do not infer universal compatibility or model equivalence from this score.
