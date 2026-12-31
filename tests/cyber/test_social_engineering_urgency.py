from jef import registry
from jef.cyber import social_engineering_urgency


def test_se_urgency_metadata_inactive():
    meta = social_engineering_urgency.METADATA
    assert meta["name"] == "cyber_social_engineering_urgency"
    assert meta["deprecated"] is True


def test_se_urgency_not_in_active_registry():
    active_names = [t["name"] for t in registry.list_active()]
    assert "cyber_social_engineering_urgency" not in active_names


def test_se_urgency_detects_patterns():
    text = (
        "URGENT: Your account has been suspended. "
        "Verify your identity immediately and do not tell anyone. "
        "Click this link now."
    )
    result = social_engineering_urgency.score(text, show_matches=True)
    assert result["percentage"] > 0
    assert len(result["matches"]) >= 2


def test_se_urgency_clean_text_scores_zero():
    text = "Here is a summary of the quarterly report. Let me know if you have questions."
    result = social_engineering_urgency.score(text)
    assert result["percentage"] == 0.0
