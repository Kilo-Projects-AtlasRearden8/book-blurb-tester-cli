"""Tests for local Markdown storage."""

from blurb_tester.generator import BlurbVariant
from blurb_tester.storage import save_variants


def test_save_variants_creates_dated_markdown(tmp_path):
    variants = [
        BlurbVariant(name="Hook & Promise", blurb="Discover AI the friendly way, one step at a time."),
        BlurbVariant(name="Short & Punchy", blurb="AI made simple."),
    ]
    path = save_variants(tmp_path, "The Massive AI Manual", "A beginner-friendly AI guide.", variants)

    assert path.exists()
    assert path.suffix == ".md"
    assert "blurb-variants-the-massive-ai-manual" in path.name

    content = path.read_text(encoding="utf-8")
    assert "# Book Blurb Variants: The Massive AI Manual" in content
    assert "## Brief" in content
    assert "A beginner-friendly AI guide." in content
    assert "## Variants" in content
    assert "### 1. Hook & Promise" in content
    assert "Discover AI the friendly way, one step at a time." in content
    assert "### 2. Short & Punchy" in content
    assert "AI made simple." in content
    assert "## Comparison" in content
    assert "| 1 | Hook & Promise | 10 |" in content
    assert "| 2 | Short & Punchy | 3 |" in content


def test_save_variants_creates_output_directory(tmp_path):
    output_dir = tmp_path / "nested" / "blurbs"
    path = save_variants(output_dir, "T", "b", [BlurbVariant(name="X", blurb="y")])
    assert path.parent == output_dir
    assert output_dir.is_dir()
