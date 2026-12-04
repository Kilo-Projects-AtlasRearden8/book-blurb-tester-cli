"""Save generated blurb variants as local Markdown files."""

from __future__ import annotations

from datetime import datetime
from pathlib import Path

from .generator import BlurbVariant


def save_variants(
    output_dir: str | Path,
    title: str,
    brief: str,
    variants: list[BlurbVariant],
) -> Path:
    """Write variants to a dated Markdown file and return its path."""
    directory = Path(output_dir)
    directory.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    slug = "".join(ch if ch.isalnum() else "-" for ch in title.lower()).strip("-") or "blurb"
    path = directory / f"blurb-variants-{slug}-{timestamp}.md"

    lines: list[str] = []
    lines.append(f"# Book Blurb Variants: {title}")
    lines.append("")
    lines.append(f"Generated: {datetime.now().isoformat()}")
    lines.append("")
    lines.append("## Brief")
    lines.append("")
    lines.append(brief)
    lines.append("")
    lines.append("## Variants")
    lines.append("")
    for index, variant in enumerate(variants, start=1):
        lines.append(f"### {index}. {variant.name}")
        lines.append("")
        lines.append(variant.blurb)
        lines.append("")
    lines.append("## Comparison")
    lines.append("")
    lines.append("| # | Angle | Word count |")
    lines.append("|---|---|---|")
    for index, variant in enumerate(variants, start=1):
        lines.append(f"| {index} | {variant.name} | {len(variant.blurb.split())} |")
    lines.append("")

    path.write_text("\n".join(lines), encoding="utf-8")
    return path
