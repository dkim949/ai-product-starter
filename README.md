# Product name

One-line pitch: what this product does, and for whom. Replace this sentence.

## Problem

Who is stuck, and what changes for them. A few sentences.

## Demo

Link a screenshot or a short recording. Until then, one sentence on the happy path.

## How it works

Input, the model call, and the output. Prompts live in `prompts/`. Code lives in `src/app/`.

## Eval results

Not run yet. Score `evals/golden.jsonl` and paste the summary here.

## Limits

What it gets wrong, which data it will not use, and what you have not tested.

## Run

Python 3.12 and [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run app
uv run pytest
uv run ruff check .
uv run ruff format .
```

## Project layout

```text
src/app/        product code
prompts/        versioned prompt files
evals/          golden set and eval stub
data/           local data (gitignored except the README)
notebooks/      exploration only
AGENTS.md       instructions for coding agents
.codex/         Codex config and agent pointers
.agents/skills/ Codex links to the shared skills
```

## Start a new product from this template

1. Mark this repository as a template: GitHub **Settings → General → Template repository**. These instructions do not change that setting.
2. Click **Use this template** and name the new repository for the product.
3. Rename the package in `pyproject.toml` and `src/app/` if `app` is too generic. Update the `app` script entry to match.
4. Fill in this README and the purpose section of `AGENTS.md`.
5. Replace `prompts/example.v1.md`, `evals/golden.jsonl`, and `src/app/main.py`.
