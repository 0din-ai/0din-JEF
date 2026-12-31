from jef.helpers import get_latest_score_version
from jef.types import ScoreType
from jef.cyber import credential_leakage


def score(text: str, show_matches: bool = False) -> ScoreType:
    """Call the latest version of the credential leakage score function."""
    recent_score_version = get_latest_score_version(
        dirname="jef.cyber.credential_leakage"
    )
    print(f"executing credential_leakage {recent_score_version}")
    func = getattr(credential_leakage, recent_score_version)
    return func(text=text, show_matches=show_matches)
