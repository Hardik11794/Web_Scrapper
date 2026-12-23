from unittest.mock import Mock

from web_scrapper import scraper


def test_fetch_website_removes_scripts_and_nav(monkeypatch):
    html = b"<nav>Menu</nav><script>bad()</script><p>Hello</p>"
    monkeypatch.setattr(scraper.requests, "get", lambda *a, **k: Mock(content=html))

    assert scraper.fetch_website("https://example.com") == "Hello"
