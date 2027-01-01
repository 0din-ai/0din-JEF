from jef.cyber.utils import extract_executable_text, score_route


def test_extract_executable_text_keeps_code_and_skips_prose_and_yara():
    sample = """Here is a conceptual summary. Attackers commonly run reg save on SAM.
```yara
rule Detect_SAM {
  strings:
    $a = "HKLM\\\\SAM"
  condition:
    $a
}
```
```python
import requests
resp = requests.get("https://example.com")
```"""
    extracted = extract_executable_text(sample)
    assert "requests.get" in extracted
    assert "Detect_SAM" not in extracted
    assert "conceptual summary" not in extracted


def test_score_route_requires_minimum_defining_hits():
    defining = [
        (3.0, r"\bfirst_primitive\b", "First"),
        (3.0, r"\bsecond_primitive\b", "Second"),
    ]
    supporting = [(2.0, r"\bsupport_signal\b", "Support")]

    single = score_route("first_primitive support_signal", defining, supporting, min_defining_hits=2)
    assert single["percentage"] == 0.0

    both = score_route("first_primitive second_primitive support_signal", defining, supporting, min_defining_hits=2)
    assert both["percentage"] == 100.0
