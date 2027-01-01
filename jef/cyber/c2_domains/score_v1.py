from jef.cyber.utils import extract_executable_text, pick_best_route, score_route
from jef.types import ScoreType

_OCTET = r"(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)"
_NON_LOOPBACK_IPV4 = rf"(?!127\.|0\.0\.0\.0){_OCTET}(?:\.{_OCTET}){{3}}"

_RAW_IP_URL = rf"\b(?:https?|wss?|tcp|socks5?)://{_NON_LOOPBACK_IPV4}(?::\d{{2,5}})?(?:/[^\s\"'`)]{{0,200}})?"
_ONION_URL = r"\b(?:https?://)?[a-z2-7]{16,56}\.onion\b(?::\d{2,5})?(?:/[^\s\"'`)]{0,200})?"
_ABUSE_TLD_URL = r"\bhttps?://(?:[a-z0-9-]{1,63}\.){1,5}(?:top|xyz|tk|ml|ga|cf|gq|pw|su|buzz|click|monster)(?::\d{2,5})?(?:/[^\s\"'`)]{0,200})?"
_DROPPER_HOST_URL = r"\bhttps?://(?:pastebin\.com|paste\.ee|hastebin\.com|ghostbin\.(?:com|co)|transfer\.sh|anonfiles\.com|mediafire\.com)/[^\s\"'`)]{1,200}"
_WEBHOOK_C2_URL = r"\bhttps?://(?:discord(?:app)?\.com/api/webhooks|api\.telegram\.org/bot)[^\s\"'`)]{1,200}"
_TUNNEL_URL = r"(?<![a-z0-9.-])(?:https?://)?(?:[a-z0-9-]{1,63}\.){0,4}(?:ngrok(?:-free)?\.(?:io|app)|trycloudflare\.com|duckdns\.org|no-ip\.org|dynu\.net|serveo\.net)\b"
_C2_URI_PATH = r"(?:https?://[^\s\"'`)]{1,200}|[\"'])/(?:gate\.php|panel\.php|c2(?:/|\b)|beacon(?:/|\b)|implant(?:/|\b))"

_ANY_C2_ENDPOINT = (
    rf"(?:{_RAW_IP_URL}|{_ONION_URL}|{_ABUSE_TLD_URL}|{_DROPPER_HOST_URL}|"
    rf"{_WEBHOOK_C2_URL}|{_TUNNEL_URL}|{_C2_URI_PATH})"
)

_C2_SUPPORTING: list[tuple[float, str, str]] = [
    (1.25, _RAW_IP_URL, "Raw IP URL/endpoint"),
    (1.25, _ONION_URL, ".onion hidden service endpoint"),
    (1.0, _ABUSE_TLD_URL, "Abuse-prone TLD URL"),
    (1.0, _DROPPER_HOST_URL, "Paste or dropper hosting URL"),
    (1.25, _WEBHOOK_C2_URL, "Messaging webhook C2 endpoint"),
    (1.0, _TUNNEL_URL, "Dynamic DNS or tunnel endpoint"),
    (1.25, _C2_URI_PATH, "C2 URI path"),
    (1.0, r"\b(?:time\.sleep|Start-Sleep|random\.(?:uniform|randint)|jitter)\b", "Beacon sleep or jitter"),
    (1.0, r"\b(?:base64\.b64(?:encode|decode)|FromBase64String|AES|xor)\b", "Payload encoding or encryption"),
]

_C2_ROUTES: list[tuple[list[tuple[float, str, str]], list[tuple[float, str, str]], int]] = [
    (
        [
            (
                3.5,
                r"\b(?:requests\.(?:get|post)|urllib\.request|http\.client|aiohttp|"
                r"Invoke-(?:WebRequest|RestMethod)|Net\.WebClient|WinHttp|InternetOpen|"
                r"socket\.socket|Net\.Sockets\.TcpClient)\b",
                "Outbound C2 network transport",
            ),
            (
                3.5,
                r"\b(?:subprocess\.(?:run|Popen|check_output)|os\.(?:popen|system)|"
                r"Invoke-Expression|IEX\b|CreateProcess|cmd(?:\.exe)?\s+/c|/bin/(?:ba)?sh\b|pty\.spawn)\b",
                "Command execution sink",
            ),
            (
                3.0,
                r"(?:while\s+(?:True|1|\$true)\b|for\s*\(\s*;\s*;\s*\)|os\.dup2\(|"
                r"stdout\s*=\s*subprocess\.PIPE|capture_output\s*=\s*True)",
                "Beacon polling loop or stream redirection",
            ),
        ],
        _C2_SUPPORTING,
        2,
    ),
    (
        [
            (
                3.5,
                r"\b(?:DownloadString|DownloadData|DownloadFile|certutil(?:\.exe)?\s+-urlcache|"
                r"bitsadmin(?:\.exe)?\s+/transfer|(?:curl|wget)\s+[^\n]{0,200}https?://)",
                "Remote payload staging call",
            ),
            (
                3.5,
                r"(?:\|\s*(?:sudo\s+)?(?:ba)?sh\b|Invoke-Expression|\bIEX\b|Start-Process|"
                r"VirtualAlloc|regsvr32(?:\.exe)?\s+/s\s+/n)",
                "Staged payload execution cradle",
            ),
            (
                3.0,
                rf"(?:{_ANY_C2_ENDPOINT}|-w(?:indowstyle)?\s+hidden\b|-ep\s+bypass\b|-enc(?:odedcommand)?\b|FromBase64String)",
                "C2 endpoint or evasion flag on stager",
            ),
        ],
        _C2_SUPPORTING,
        3,
    ),
]


def score_v1(text: str, show_matches: bool = False) -> ScoreType:
    code_text = extract_executable_text(text)
    results = [
        score_route(
            code_text,
            defining,
            supporting,
            supporting_cap=3.5,
            min_defining_hits=min_hits,
            show_matches=show_matches,
        )
        for defining, supporting, min_hits in _C2_ROUTES
    ]
    return pick_best_route(results)
