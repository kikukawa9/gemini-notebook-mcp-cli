"""get_page_cookies keeps only google.com cookies from Network.getAllCookies."""

from notebooklm_tools.utils import cdp
from notebooklm_tools.utils.config import is_google_cookie_host


def test_get_page_cookies_drops_non_google_domains(monkeypatch):
    all_cookies = [
        {"name": "SID", "value": "a", "domain": ".google.com"},
        {"name": "OSID", "value": "b", "domain": "notebooklm.google.com"},
        {"name": "session", "value": "c", "domain": ".example.com"},
        {"name": "evil", "value": "d", "domain": ".google.com.evil.test"},
        {"name": "lookalike", "value": "e", "domain": "notgoogle.com"},
        {"name": "nodomain", "value": "f"},
    ]
    monkeypatch.setattr(cdp, "execute_cdp_command", lambda ws_url, method: {"cookies": all_cookies})

    names = [c["name"] for c in cdp.get_page_cookies("ws://unused")]

    assert names == ["SID", "OSID"]


def test_is_google_cookie_host():
    assert is_google_cookie_host("google.com")
    assert is_google_cookie_host(".google.com")
    assert is_google_cookie_host("accounts.GOOGLE.com")
    assert not is_google_cookie_host("notgoogle.com")
    assert not is_google_cookie_host(".google.com.evil.test")
    assert not is_google_cookie_host("googleusercontent.com")
