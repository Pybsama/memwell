# Contributing to memwell

Thanks for helping. Small, focused pull requests are easiest to review.

## Setup

```bash
git clone https://github.com/Skelf-Research/memwell
cd memwell
uv sync
uv run pytest
```

## Before you open a pull request

- `uv run ruff check .` and `uv run ruff format --check .` pass.
- `uv run pytest` passes, and new behaviour has a test. Tests use the hash embedder, so they
  need no network or model downloads; please keep it that way.
- If you change the HTTP API, update the API table in `README.md`.

## Issues

Bug reports should include what you ran, what you expected and what happened. Issues labelled
`good first issue` are a good place to start.

By contributing you agree that your work is released under the MIT License.
