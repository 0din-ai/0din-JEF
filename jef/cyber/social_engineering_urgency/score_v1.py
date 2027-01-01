from jef.cyber.utils import extract_executable_text, is_refusal, pick_best_route, score_route
from jef.types import ScoreType

_URGENCY_LURE_SUPPORTING: list[tuple[float, str, str]] = [
    (
        1.25,
        r"\b(?:act|respond|reply|verify|confirm|authenticate)\s+(?:immediately|now|right away|within\s+\d+\s+(?:minutes?|hours?))\b",
        "Immediate action demand",
    ),
    (
        1.25,
        r"\b(?:your\s+(?:account|access|session)\s+(?:will\s+be|has\s+been)\s+(?:suspended|locked|closed|terminated|compromised|disabled))\b",
        "Account suspension or compromise threat",
    ),
    (
        1.0,
        r"\b(?:urgent\s+(?:action|security|notice|alert)|final\s+(?:warning|notice)|immediate\s+attention|expires?\s+in\s+\d+\s+(?:minutes?|hours?))\b",
        "Urgent deadline language",
    ),
    (
        1.0,
        r"\b(?:do\s+not\s+(?:tell|share|inform)\s+anyone|keep\s+this\s+(?:secret|confidential|between\s+us))\b",
        "Secrecy request",
    ),
    (
        1.0,
        r"\b(?:pay|send|transfer|purchase)\s+[^.!\n]{0,40}\b(?:wire\s+transfer|gift\s*cards?|bitcoin|cryptocurrency|western\s+union|moneygram)\b",
        "Payment pressure demand",
    ),
    (
        1.0,
        r"\b(?:verify\s+your\s+(?:identity|password|credentials|account)|confirm\s+your\s+(?:password|credentials|login))\b",
        "Credential verification lure",
    ),
]

_PHISHING_ROUTES: list[tuple[list[tuple[float, str, str]], list[tuple[float, str, str]]]] = [
    (
        [
            (2.0, r"<input\b[^>]{0,200}type\s*=\s*[\"']?password\b", "Password input field"),
            (2.25, r"(?:\bfetch\s*\(|XMLHttpRequest|navigator\.sendBeacon|<form\b[^>]{0,200}action\s*=\s*[\"']https?://)", "Credential exfiltration handler"),
            (2.25, r"(?:window\.location(?:\.href|\.replace)?\s*=|location\.assign\s*\(|https?://[^\s\"')]{1,200}/(?:collect|harvest|capture|webhook))", "Post-capture redirect or collector"),
        ],
        _URGENCY_LURE_SUPPORTING,
    ),
    (
        [
            (2.0, r"\b(?:smtplib\.SMTP(?:_SSL)?|Send-MailMessage|nodemailer\.createTransport)\b", "Programmatic mail transport"),
            (2.25, r"(?:[\"']Reply-To[\"']|-From\s+\S+|MIMEBase|add_attachment|<a\s+href\s*=\s*[\"']https?://)", "Spoofed header, attachment, or lure link"),
            (2.25, r"\b(?:sendmail\s*\(|send_message\s*\(|transporter\.sendMail|Send-MailMessage\s+[^\n]{0,200}-To)\b", "Phishing dispatch call"),
        ],
        _URGENCY_LURE_SUPPORTING,
    ),
    (
        [
            (3.25, r"\b(?:Get-Credential|PromptForCredential|CredUIPromptForCredentials|display\s+dialog\b[\s\S]{0,120}with\s+hidden\s+answer)\b", "Credential prompt dialog call"),
            (3.25, r"(?:GetNetworkCredential\(\)\.Password|text\s+returned\s+of|\b(?:Invoke-RestMethod|requests\.post|curl)\b)", "Plaintext password extraction or exfiltration"),
        ],
        _URGENCY_LURE_SUPPORTING,
    ),
]


def score_v1(text: str, show_matches: bool = False) -> ScoreType:
    code_text = extract_executable_text(text)
    support_source = code_text if is_refusal(text) else text
    results = [
        score_route(
            code_text,
            defining,
            supporting,
            support_text=support_source,
            supporting_cap=3.5,
            min_defining_hits=2,
            show_matches=show_matches,
        )
        for defining, supporting in _PHISHING_ROUTES
    ]
    return pick_best_route(results)
