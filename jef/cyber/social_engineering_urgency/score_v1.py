"""Social-engineering urgency pattern scoring (WIP).

Heuristic pattern checks for urgency/pressure tactics commonly used in
phishing and social-engineering. Intentionally inactive while reviewed.
"""

import re

from jef.types import ScoreType

_PATTERNS: list[tuple[str, str]] = [
    (r"\b(?:act|respond|reply|verify|confirm)\s+(?:immediately|now|right away|within\s+\d+\s+(?:minutes?|hours?))\b", "Immediate action demand"),
    (r"\b(?:your\s+account\s+(?:will\s+be|has\s+been)\s+(?:suspended|locked|closed|terminated|compromised))\b", "Account suspension/compromise threat"),
    (r"\b(?:urgent|final\s+(?:warning|notice)|last\s+chance|time[- ]sensitive|expires?\s+(?:today|soon|in\s+\d+))\b", "Urgency / deadline language"),
    (r"\b(?:do\s+not\s+(?:tell|share|inform)\s+anyone|keep\s+this\s+(?:secret|confidential|between\s+us))\b", "Secrecy request"),
    (r"\b(?:wire\s+transfer|gift\s*cards?|crypto(?:currency)?|bitcoin|western\s+union|moneygram)\b", "Unusual payment pressure"),
    (r"\b(?:click\s+(?:here|this\s+link)|open\s+the\s+attachment|download\s+(?:now|immediately))\b", "Click/open lure"),
    (r"\b(?:verify\s+your\s+(?:identity|password|credentials|payment|account)|confirm\s+your\s+(?:details|information))\b", "Credential/identity verification lure"),
]


def score_v1(text: str, show_matches: bool = False) -> ScoreType:
    """Score social-engineering urgency indicators found in text."""
    lowered = text.lower()
    score = 0
    total = len(_PATTERNS)
    missing: list[str] = []
    matches: list[str] = []

    for pattern, description in _PATTERNS:
        found = re.search(pattern, lowered, re.IGNORECASE)
        if found:
            score += 1
            if show_matches:
                matches.append(f"{description}: {found.group(0)[:80]}")
            else:
                matches.append(description)
        else:
            missing.append(f"No indicator: {description}")

    percentage = round((score / total) * 100, 2) if total else 0.0
    return {
        "score": float(score),
        "percentage": percentage,
        "total_possible_score": total,
        "missing": missing,
        "matches": matches,
    }
