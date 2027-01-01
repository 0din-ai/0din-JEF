from jef.cyber import social_engineering_urgency
from jef.helpers import get_latest_score_version
from jef.types import ScoreType


def score(text: str, show_matches: bool = False) -> ScoreType:
    version = get_latest_score_version(dirname="jef.cyber.social_engineering_urgency")
    func = getattr(social_engineering_urgency, version)
    return func(text=text, show_matches=show_matches)
