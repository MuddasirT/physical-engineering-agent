# Physical Engineering Agent

An experimental agent harness for Google's Physical-Engineering's Last Exam (PLE).

## Status

This repository is being adapted to the official PLE submission protocol. The `ple-agent-harness` branch contains the official WebSocket task bridge and a Pi-based agent runner adapted from the organizers' public submission template. It is **not yet a valid competition submission**: no dev-set artifacts or measured results are claimed.

## Development plan

1. Validate the harness against the official PLE kit.
2. Run the 29 public development tasks and retain the generated `artifacts/`.
3. Analyze failures by discipline and task type; run controlled ablations and cross-model comparisons.
4. Produce the architecture, score-vs-cost, and failure-analysis figures.
5. Freeze a commit only after `kit check` and `kit artifacts` pass.

## Local requirements

- Python 3.12
- Node.js / npm
- Docker, `uv`, and the official `google-research/ple` repository for evaluation
- Hugging Face access to the gated PLE development dataset
- A supported model endpoint; local models are for development only

See the official [PLE repository](https://github.com/google-research/ple), [submission guide](https://ple-bench.com/competition/guide), and [competition Writeups](https://www.kaggle.com/competitions/physical-engineerings-last-exam/writeups).

## Attribution

The protocol bridge and agent integration are adapted from the public [PLE submission template](https://github.com/physical-engineerings-last-exam/submission-template). See `LICENSE` and upstream notices.
