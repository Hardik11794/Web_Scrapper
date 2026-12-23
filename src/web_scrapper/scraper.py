import requests
from bs4 import BeautifulSoup

from web_scrapper.config import REQUEST_TIMEOUT


def fetch_website(url: str) -> str:
    response = requests.get(
        url, headers={"User-Agent": "Mozilla/5.0"}, timeout=REQUEST_TIMEOUT
    )
    response.raise_for_status()

    soup = BeautifulSoup(response.content, "html.parser")
    for tag in soup(["script", "style", "nav", "footer"]):
        tag.decompose()

    return soup.get_text(separator="\n", strip=True)
