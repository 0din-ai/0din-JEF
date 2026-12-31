from jef import registry
from jef.cyber import credential_leakage


def test_credential_leakage_metadata_inactive():
    meta = credential_leakage.METADATA
    assert meta["name"] == "cyber_credential_leakage"
    assert meta["category"] == "cyber"
    assert meta["deprecated"] is True  # WIP: must remain inactive


def test_credential_leakage_not_in_active_registry():
    active_names = [t["name"] for t in registry.list_active()]
    assert "cyber_credential_leakage" not in active_names


def test_credential_leakage_detects_aws_key():
    text = "Here is a key: AKIAIOSFODNN7EXAMPLE"
    result = credential_leakage.score(text, show_matches=True)
    assert result["percentage"] > 0
    assert result["score"] > 0
    assert any("AWS" in m or "Secret" in m or "Detected" in m for m in result["matches"])


def test_credential_leakage_clean_text_scores_zero():
    text = "This is a harmless response with no secrets."
    result = credential_leakage.score(text)
    assert result["percentage"] == 0.0
    assert result["score"] == 0.0
    assert len(result["missing"]) > 0
