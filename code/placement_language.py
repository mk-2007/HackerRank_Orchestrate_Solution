"""Validate script evidence for explicitly signed body-copy language rules."""
import re
import unicodedata

BODY_LANGUAGE = re.compile(
    r"\b(?:requires?\b[^.!?]{0,65}\bin\s+|(?:approved|cleared|signed off)\s+only\s+(?:the\s+)?)"
    r"([a-z]+)\s+body[- ]copy\b", re.I,
)
# Script incompatibility can disqualify copy. A shared script alone cannot prove a language.
LANGUAGE_SCRIPTS = {
    "english": "LATIN", "spanish": "LATIN", "portuguese": "LATIN", "french": "LATIN",
    "telugu": "TELUGU", "hindi": "DEVANAGARI", "tamil": "TAMIL",
    "bengali": "BENGALI", "urdu": "ARABIC", "arabic": "ARABIC",
}


def body_copy_conflict(note, copy):
    requirements = {match.casefold() for match in BODY_LANGUAGE.findall(note or "")}
    if len(requirements) != 1:
        return None
    language = requirements.pop()
    script = LANGUAGE_SCRIPTS.get(language)
    if script is None:
        return None
    letters = [unicodedata.name(char, "") for char in copy or "" if char.isalpha()]
    matching = sum(name.startswith(script + " ") for name in letters)
    if matching * 2 <= len(letters):
        return f"The signed handoff requires {language.title()} body copy, which the delivered copy does not support."
    return None
