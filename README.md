# blurb-tester

Local-first CLI for generating and comparing book-blurb variants against an
OpenAI-compatible endpoint (default Ollama). No API key, no secrets, no cloud
round trip required. Built and maintained by Asdale Dynamics, LLC.

## What it does

Self-published authors often guess at their book blurb or pay an editor
$100-$500 per blurb. `blurb-tester` generates several variants from a short
book brief, one run at a time, against a locally running model (Ollama by
default), and saves the results as dated Markdown files you can compare side
by side.

It fits Asdale Dynamics, LLC's focus on practical, beginner-friendly author
and small-business tools that the LLC can publish or sell.

## Installation

```bash
pip install .
```

Or run straight from the source folder:

```bash
python3 -m blurb_tester --help
```

## Usage

Start a local OpenAI-compatible endpoint, for example Ollama:

```bash
ollama serve
```

Pull a model (optional, Ollama pulls on first use):

```bash
ollama pull llama3.2
```

Generate four blurb variants for a book and save them to `blurb-output/`:

```bash
blurb-tester generate "The Massive AI Manual" \
  "A beginner-friendly guide to AI tools, written plain English like a friend would explain it." \
  --variants 4 \
  --model llama3.2 \
  --temperature 0.8 \
  --output blurb-output
```

Example output:

```
Saved 4 variants to blurb-output/blurb-variants-the-massive-ai-manual-20261204-TIMESTAMP.md
1. Hook & Promise (42 words)
2. Emotion-First (38 words)
3. Authority & Credibility (44 words)
4. Short & Punchy (22 words)
```

Open the saved Markdown file to read and compare the variants:

```bash
ls blurb-output/
cat blurb-output/blurb-variants-the-massive-ai-manual-*.md
```

Use a different OpenAI-compatible endpoint:

```bash
blurb-tester generate "My Book" "A short description of the book." \
  --endpoint http://localhost:1234 \
  --model local-model
```

## Options

```
generate TITLE BRIEF
  --variants INT      Number of variants to generate (default: 4)
  --endpoint URL      Endpoint base URL (default: http://localhost:11434)
  --model NAME        Model name (default: llama3.2)
  --temperature FLOAT Sampling temperature (default: 0.8)
  --output DIR        Output directory (default: blurb-output)
```

## Output format

Each run writes a dated Markdown file containing the title, the brief, one
section per variant, and a comparison table with word counts. Files are saved
locally only; nothing is uploaded.

## Tests

Run the test suite offline with a mock endpoint (no API keys, no network):

```bash
python3 -m pytest
```

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See LICENSE.

## Credit

Built by Asdale Dynamics, LLC (Indiana, formed Oct 2026) — beginner-friendly AI
education, books, and practical author tools. Learn more at
dylanasdale.github.io.
