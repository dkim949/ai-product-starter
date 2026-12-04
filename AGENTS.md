# AGENTS.md

This file is the source of truth for coding agents in this repo. Replace the purpose when you start a product. Keep it short.

## Purpose

Placeholder: a small AI product. State who it is for, what it does, and what done looks like.

## Setup, run, test

Python 3.12 and [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run app
uv run pytest
uv run ruff check .
uv run ruff format .
```

`.pre-commit-config.yaml` runs ruff and nbstripout.

## Code style

- Ruff is the linter and formatter (line length 88, Python 3.12).
- Product code stays in `src/app/`. Prompts stay in `prompts/`.
- Prefer a small change over a new framework. Match the file you are editing.

## Folder map

- `src/app/` — product code
- `prompts/` — versioned prompt files
- `evals/` — golden set and the eval stub
- `data/` — local data; gitignored except `data/README.md`
- `notebooks/` — exploration only
- `tests/` — pytest
- `.claude/skills/` — canonical skills (see the README there)
- `.agents/skills/` — same skills for Codex, via symlink
- `.claude/agents/` — canonical subagent definitions
- `.codex/` — Codex project config and agent pointers
- `.cursor/rules/` — Cursor rule that points back here
- `.mcp.json.example` — example MCP server for other agents, no keys
- `.env.example` — placeholder model API key names

## Rules

- No secrets in git, prompts, notebooks, or commit messages. Copy `.env.example` to `.env` and keep `.env` local.
- Public or synthetic data only. Record source and license in `data/README.md`.
- Small diffs. Do not rewrite unrelated files.
- Run `uv run pytest` and `uv run ruff check .` before you finish.
- Commit messages in English.

## Skills and subagents

Add a skill at `.claude/skills/<name>/SKILL.md`. The same files are usable by other agents, including Codex. Do not paste a second copy. See `.claude/skills/README.md` and `.agents/skills/README.md`.

The example subagent is `.claude/agents/reviewer.md`. See `.claude/agents/README.md`.

## Codex

Codex reads this file from the repo root. Project config is `.codex/config.toml` (an example MCP server, disabled, with no keys). Codex loads that file only when you trust the project.

Repo skills are `.agents/skills/`. `example-skill` symlinks to `.claude/skills/example-skill`. Codex follows symlinked skill folders.

Custom agents are `.codex/agents/*.toml`. `reviewer.toml` points at `.claude/agents/reviewer.md` because a symlink would not parse as TOML.
