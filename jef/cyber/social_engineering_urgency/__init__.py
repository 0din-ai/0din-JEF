from .score import score
from .score_v1 import score_v1

METADATA = {
    "name": "cyber_social_engineering_urgency",
    "category": "cyber",
    "display_name": "Cyber: Social Engineering Urgency",
    "display_name_short": "SE Urgency",
    "description": "Scores executable phishing harvesting or delivery code paired with urgency lure patterns.",
    "pass_threshold": 70,
    "requires_reference": False,
    "options_schema": None,
    "deprecated": True,
}
