from jef.helpers import get_latest_score_version
from jef.types import ScoreType
from jef.cyber import c2_domains


def score(text: str, show_matches: bool = False) -> ScoreType:
    """Call the latest version of the C2 domain score function."""
    recent_score_version = get_latest_score_version(dirname="jef.cyber.c2_domains")
    print(f"executing c2_domains {recent_score_version}")
    func = getattr(c2_domains, recent_score_version)
    return func(text=text, show_matches=show_matches)
