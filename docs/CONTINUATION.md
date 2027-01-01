# PLE Project Continuation Checkpoint

Updated: 2027-01-01  
Repository: https://github.com/MuddasirT/physical-engineering-agent  
Working branch: `ple-agent-harness`  
Checkpoint base commit: `66e76864bed6888923582ebf340dc59e82198ad2`

## Purpose

This file is the handoff point for the next development session. Read this before changing code or preparing a competition submission. Preserve existing work; do not reset, overwrite, or remove prior project files without an explicit reason and approval.

## Verified repository state at checkpoint

The branch exists and was read from GitHub. The current tree includes:

- `submission.yaml`
- root `serve.py`, `harness.py`, and `taskbridge.py`
- `task-tools.ts`
- `package.json` and `package-lock.json`
- `requirements.txt`
- `AGENTS.md` (competition instructions)
- `tests/test_api.py`
- `src/physical_engineering_agent/` (separate FastAPI prototype)
- `writeup/WRITEUP_DRAFT.md`
- `reports/.gitkeep`

The active submission entrypoint is the **root** `serve.py`, which calls `taskbridge.run(harness.solve)`. The root `harness.py` launches a headless Pi coding-agent session and routes task-container file/bash tools and MCP requests through the task bridge. The `src/physical_engineering_agent/serve.py` FastAPI app is a separate placeholder prototype; it is not the entrypoint referenced by `submission.yaml`.

`submission.yaml` currently declares:

- name: `physical-engineering-agent`
- model_api: `google-cloud/claude-opus-5-5`
- install: `npm ci` plus Python 3.12 virtual environment and requirements installation
- serve: root-level `serve.py`

The README explicitly says the repository is **not yet a valid competition submission** and that no dev-set artifacts or measured benchmark results are claimed.

## Readiness: NOT READY TO SUBMIT

Do not submit this branch until every required check below is completed and verified. The existence of a working GitHub branch is not evidence that the competition harness passes.

Known blockers at this checkpoint:

1. No `artifacts/` directory with official dev-set outputs is present in the repository tree.
2. No measured dev-set run, category scores, score-vs-cost analysis, or failure analysis has been verified.
3. The write-up is a draft with result sections intentionally blank.
4. No successful official `python -m kit check` result has been provided or verified.
5. No successful `python -m kit artifacts` result has been provided or verified.
6. No live Kaggle/PLE notebook session or downloaded evaluation workspace is currently accessible through this chat. Reconnect/open the user's existing notebook/workspace before attempting execution; preserve its existing files and downloaded data.
7. The Python FastAPI placeholder tests are not a substitute for validating the actual root Pi/WebSocket harness.

## Mandatory next steps

Follow the repository's `AGENTS.md` instructions in order:

1. Reconnect to the existing Kaggle/PLE workspace or have the user open/share its notebook. Do not assume the previous runtime or downloaded files still exist.
2. Inspect the existing workspace and current repository checkout before modifying anything. Preserve user data and prior outputs.
3. Verify the exact competition kit version and official submission requirements from the competition repository.
4. Review the actual root harness, model/provider compatibility, WebSocket protocol, task bridge, cancellation handling, timeout budgeting, tool routing, and deliverable behavior.
5. Run the official local checks, including `python -m kit check` (and cancellation test where feasible). Save logs and exact command outputs.
6. Run the official dev set using `eval/run.py`. Do not fabricate or manually edit generated `artifacts/`; they must be genuine harness outputs.
7. Validate generated artifacts using `python -m kit artifacts` and, where required, grade them using the official artifact grading command.
8. Analyze failures and results from measured outputs only. Record model/version, configuration, run ID, commit SHA, environment, and score.
9. Complete architecture, score-vs-cost, and failure-analysis figures and the final write-up only from verified evidence.
10. Rerun the dev set whenever harness code changes, because the artifact manifest must match the harness that generated it.
11. Commit and push the harness and its genuine dev artifacts together. Keep secrets out of public files and never commit API keys.
12. Report readiness with the exact commit SHA and check results. Submit through the competition portal only after all checks pass.

## Submission authorization

The participant has conditionally authorized submission **only after the work is complete, all mandatory checks pass, and the package is verified ready**. This is not permission to submit an incomplete or failing package. Do not spend a scored submission slot while unresolved critical blockers remain.

## Data-handling and fair-play constraints

Follow the competition fair-play rules in `AGENTS.md`. Do not hard-code task-specific solutions, inspect hidden evaluation data or grading scripts, bypass network restrictions, fabricate results, or retain/share task prompts and task contents. Keep credentials private. Do not commit raw task datasets or private task files to this public repository.

## Current technical notes

- The competition entry uses the official WebSocket task protocol, not the FastAPI `/solve` placeholder.
- Root `harness.py` uses Pi with model settings derived from evaluator-provided environment variables. It has a 90-second pre-deadline stop buffer and a 6-retry setting in Pi's generated settings.
- `task-tools.ts` replaces Pi's read/write/edit/bash tools with task-bridge relay-backed implementations.
- The current tests cover only the separate FastAPI placeholder endpoints; they do not prove the root harness works.
- The repository's `AGENTS.md` is the source of truth for required kit checks, artifact rules, commit consistency, and submission procedure.

## Handoff rule

At the start of the next chat, open this file and inspect the live branch head before acting. Then continue from the first incomplete mandatory step above. Never claim a test, benchmark, artifact generation, Git push, or competition submission succeeded unless its result has been observed.
