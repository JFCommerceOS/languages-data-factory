import re

MULTISPACE_RE = re.compile(r"\s+")
REPEATED_TOKEN_RE = re.compile(r"\b(\w+)(?:\s+\1\b)+", re.IGNORECASE)


def normalize_khmer_text(text: str) -> str:
    text = text.strip()
    text = MULTISPACE_RE.sub(" ", text)
    text = REPEATED_TOKEN_RE.sub(r"\1", text)
    return text


def khmer_ratio(text: str) -> float:
    if not text:
        return 0.0
    khmer_chars = sum(1 for c in text if "\u1780" <= c <= "\u17FF")
    visible_chars = sum(1 for c in text if not c.isspace())
    if visible_chars == 0:
        return 0.0
    return khmer_chars / visible_chars
