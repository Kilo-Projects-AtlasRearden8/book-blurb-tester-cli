"""Package public API for blurb-tester."""

from .client import BlurbClientError, ChatMessage, OpenAICompatibleClient
from .generator import BlurbVariant, generate_variants
from .storage import save_variants

__all__ = [
    "BlurbClientError",
    "ChatMessage",
    "OpenAICompatibleClient",
    "BlurbVariant",
    "generate_variants",
    "save_variants",
]

__version__ = "0.1.0"
