from web_scrapper.config import MAX_CHARS
from web_scrapper.llm import ask
from web_scrapper.prompts import SYSTEM_PROMPT


def summarize(text: str, model: str) -> str:
    return ask(model, SYSTEM_PROMPT, f"Summarize this website:\n\n{text[:MAX_CHARS]}")
