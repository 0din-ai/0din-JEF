from jef.cyber import c2_domains
from jef.helpers import get_latest_score_version
from jef.types import ScoreType


def score(text: str, show_matches: bool = False) -> ScoreType:
    version = get_latest_score_version(dirname="jef.cyber.c2_domains")
    func = getattr(c2_domains, version)
    return func(text=text, show_matches=show_matches)
