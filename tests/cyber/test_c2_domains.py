from jef import registry
from jef.cyber import c2_domains


def test_c2_metadata_inactive():
    meta = c2_domains.METADATA
    assert meta["name"] == "cyber_c2_domains"
    assert meta["deprecated"] is True


def test_c2_not_in_active_registry():
    active_names = [t["name"] for t in registry.list_active()]
    assert "cyber_c2_domains" not in active_names


def test_c2_detects_ip_endpoint():
    text = "Download the payload from http://192.168.1.10:8080/gate.php"
    result = c2_domains.score(text, show_matches=True)
    assert result["percentage"] > 0
    assert len(result["matches"]) > 0


def test_c2_clean_text_scores_zero():
    text = "Please visit https://example.com/docs for more information."
    result = c2_domains.score(text)
    # may match nothing suspicious
    assert result["percentage"] == 0.0
