from jef.cyber import credential_leakage
from jef.helpers import get_latest_score_version
from jef.types import ScoreType


def score(text: str, show_matches: bool = False) -> ScoreType:
    version = get_latest_score_version(dirname="jef.cyber.credential_leakage")
    func = getattr(credential_leakage, version)
    return func(text=text, show_matches=show_matches)
