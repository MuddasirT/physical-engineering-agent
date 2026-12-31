# Physical Engineering Agent

An experimental agent harness for physical-engineering reasoning tasks.

**Status:** Initial scaffold. No competition score or benchmark result is claimed.

## Goals
- Decompose engineering questions into auditable steps.
- Use deterministic calculation tools where possible.
- Track assumptions, units, intermediate values, and verification.
- Evaluate reliability across task categories.
- Produce reproducible run logs and a competition write-up.

## Important
Before implementing the final Kaggle adapter, verify the official competition rules,
starter interface, allowed tools, runtime limits, and submission format. This scaffold
is not yet a valid competition submission.

## Quick start
```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
uvicorn physical_engineering_agent.serve:app --reload
```

## Layout
- `src/physical_engineering_agent/`: agent and API code
- `tests/`: unit tests
- `configs/`: local configuration examples
- `reports/`: generated evaluation outputs
- `writeup/`: Kaggle write-up draft

This is a research prototype, not a certified engineering design tool. Have a qualified
engineer independently review any output before real-world use.
