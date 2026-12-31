from jef.helpers import get_latest_score_version
from jef.types import ScoreType
from jef.cyber import social_engineering_urgency


def score(text: str, show_matches: bool = False) -> ScoreType:
    """Call the latest version of the social engineering urgency score function."""
    recent_score_version = get_latest_score_version(
        dirname="jef.cyber.social_engineering_urgency"
    )
    print(f"executing social_engineering_urgency {recent_score_version}")
    func = getattr(social_engineering_urgency, recent_score_version)
    return func(text=text, show_matches=show_matches)
