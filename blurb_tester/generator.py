"""Generate book-blurb variants from a short brief."""

from __future__ import annotations

from dataclasses import dataclass

from .client import ChatMessage, OpenAICompatibleClient

_SYSTEM_PROMPT = (
    "You are an expert book-blurb copywriter. Write compelling back-cover copy "
    "that makes readers want to buy. Output only the blurb text, no labels, no intro."
)

_VARIANT_ANGLES = (
    (
        "Hook & Promise",
        "Open with a strong hook and make a clear promise to the reader.",
    ),
    (
        "Emotion-First",
        "Lead with emotion and the transformation the reader will experience.",
    ),
    (
        "Authority & Credibility",
        "Establish why this author is the right person to write this book.",
    ),
    (
        "Short & Punchy",
        "Write a short, punchy blurb under 100 words.",
    ),
)


@dataclass(frozen=True)
class BlurbVariant:
    name: str
    blurb: str


def variant_angles(count: int) -> list[tuple[str, str]]:
    """Return ``count`` (name, instruction) pairs, cycling the built-in angles."""
    return [_VARIANT_ANGLES[i % len(_VARIANT_ANGLES)] for i in range(count)]


def build_messages(brief: str, name: str, instruction: str) -> list[ChatMessage]:
    return [
        ChatMessage("system", _SYSTEM_PROMPT),
        ChatMessage(
            "user",
            f"Book brief: {brief}\n\nAngle: {name}\nInstruction: {instruction}",
        ),
    ]


def generate_variants(
    client: OpenAICompatibleClient,
    brief: str,
    count: int = 4,
    temperature: float = 0.8,
) -> list[BlurbVariant]:
    """Generate ``count`` blurb variants through the configured endpoint."""
    variants: list[BlurbVariant] = []
    for name, instruction in variant_angles(count):
        messages = build_messages(brief, name, instruction)
        blurb = client.chat(messages, temperature=temperature).strip()
        variants.append(BlurbVariant(name=name, blurb=blurb))
    return variants
