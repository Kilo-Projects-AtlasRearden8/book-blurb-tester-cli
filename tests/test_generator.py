"""Tests for blurb variant generation (mock endpoint)."""

from blurb_tester.client import ChatMessage, OpenAICompatibleClient
from blurb_tester.generator import BlurbVariant, build_messages, generate_variants, variant_angles


def test_variant_angles_cycles():
    assert variant_angles(2) == [
        ("Hook & Promise", "Open with a strong hook and make a clear promise to the reader."),
        ("Emotion-First", "Lead with emotion and the transformation the reader will experience."),
    ]
    assert variant_angles(5)[4] == variant_angles(1)[0]


def test_build_messages_shape():
    messages = build_messages("A memoir about nursing.", "Hook & Promise", "Open strong.")
    assert messages[0] == ChatMessage(
        "system",
        "You are an expert book-blurb copywriter. Write compelling back-cover copy "
        "that makes readers want to buy. Output only the blurb text, no labels, no intro.",
    )
    assert messages[1].role == "user"
    assert "A memoir about nursing." in messages[1].content


def test_generate_variants_returns_count(client):
    variants = generate_variants(client, "A memoir about nursing and AI", count=3, temperature=0.7)
    assert len(variants) == 3
    assert all(isinstance(v, BlurbVariant) for v in variants)
    assert all(v.blurb for v in variants)
    assert all(v.name for v in variants)
    assert all(v.blurb.startswith("[mock blurb for:") for v in variants)


def test_generate_variants_defaults(client):
    variants = generate_variants(client, "brief")
    assert len(variants) == 4
