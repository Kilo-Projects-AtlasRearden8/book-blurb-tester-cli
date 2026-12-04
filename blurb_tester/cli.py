"""Command-line interface for blurb-tester."""

from __future__ import annotations

import argparse
import sys

from .client import BlurbClientError, OpenAICompatibleClient
from .generator import generate_variants
from .storage import save_variants

DEFAULT_ENDPOINT = "http://localhost:11434"
DEFAULT_MODEL = "llama3.2"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="blurb-tester",
        description="Generate and compare book-blurb variants locally against an OpenAI-compatible endpoint (default Ollama).",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    generate = subparsers.add_parser(
        "generate", help="Generate blurb variants and save them as Markdown."
    )
    generate.add_argument("title", help="Book title")
    generate.add_argument("brief", help="Short description of the book and its target reader")
    generate.add_argument("--variants", type=int, default=4, help="Number of variants to generate (default: 4)")
    generate.add_argument("--endpoint", default=DEFAULT_ENDPOINT, help=f"Endpoint base URL (default: {DEFAULT_ENDPOINT})")
    generate.add_argument("--model", default=DEFAULT_MODEL, help=f"Model name (default: {DEFAULT_MODEL})")
    generate.add_argument(
        "--temperature", type=float, default=0.8, help="Sampling temperature (default: 0.8)"
    )
    generate.add_argument("--output", default="blurb-output", help="Output directory (default: blurb-output)")
    generate.set_defaults(func=_cmd_generate)

    return parser


def _cmd_generate(args: argparse.Namespace) -> int:
    client = OpenAICompatibleClient(base_url=args.endpoint, model=args.model, timeout=120.0)
    try:
        variants = generate_variants(
            client,
            args.brief,
            count=args.variants,
            temperature=args.temperature,
        )
    except BlurbClientError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    path = save_variants(args.output, args.title, args.brief, variants)
    print(f"Saved {len(variants)} variants to {path}")
    for index, variant in enumerate(variants, start=1):
        print(f"{index}. {variant.name} ({len(variant.blurb.split())} words)")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
