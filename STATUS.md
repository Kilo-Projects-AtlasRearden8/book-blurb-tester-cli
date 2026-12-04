# STATUS

## What was built

`blurb-tester` — a local-first Python CLI (package `blurb_tester`) for authors
to generate and compare book-blurb variants against an OpenAI-compatible
endpoint (default Ollama), saving results locally as dated Markdown.

Components:
- `blurb_tester/client.py` — `OpenAICompatibleClient` over `/chat/completions`
  (urllib, no external HTTP deps, no API keys).
- `blurb_tester/generator.py` — `generate_variants()` producing named variants
  (Hook & Promise, Emotion-First, Authority & Credibility, Short & Punchy).
- `blurb_tester/storage.py` — `save_variants()` writing a dated Markdown file
  with brief, per-variant sections, and a comparison table.
- `blurb_tester/cli.py` — `blurb-tester generate TITLE BRIEF [...]` entry point
  plus `python3 -m blurb_tester` support.
- `tests/` — 11 tests with a mock OpenAI-compatible HTTP server (no keys, no
  network): client, generator, storage.
- `LICENSE` — MIT, Copyright (c) 2026 Asdale Dynamics, LLC.
- `README.md` — usage with copy-paste commands, credits Asdale Dynamics, LLC.
- `pyproject.toml` — project metadata and `blurb-tester` console script.

## How to run it

```bash
# install
pip install .

# start a local endpoint (Ollama)
ollama serve
ollama pull llama3.2

# generate and compare four blurb variants
blurb-tester generate "The Massive AI Manual" \
  "A beginner-friendly guide to AI tools, written plain English like a friend would explain it." \
  --variants 4 --model llama3.2 --temperature 0.8 --output blurb-output

# or run from source without installing
python3 -m blurb_tester generate "Title" "Brief" --output blurb-output
```

## Verification results

- `python3 -m compileall blurb_tester tests` — OK, all sources compile.
- `python3 -m pytest` — 11 passed, 0 failed (mock endpoint, offline, no keys).
- `python3 -m blurb_tester --help` / `generate --help` — OK.
- LICENSE copyright line is exactly `Copyright (c) 2026 Asdale Dynamics, LLC`.
- README.md credits Asdale Dynamics, LLC and includes a Usage section with
  copy-paste commands.
- No secrets, API keys, or personal data in any file.
- No `.github/workflows` directory created.
- Not a git remote, nothing pushed or published.

## Known gaps

- Requires a separately running OpenAI-compatible endpoint (e.g. Ollama); the
  CLI itself does not start or manage a model server.
- The default model (`llama3.2`) must be pulled in Ollama before first use.
- Each run writes one dated Markdown file; there is no cross-run index or
  variant voting/selection feature (kept small per scope).
- Tests use a mock endpoint; no live-endpoint tests (intentional: offline,
  key-free).
