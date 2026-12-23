from web_scrapper.config import JUDGE_MODEL, MAX_CHARS
from web_scrapper.llm import ask
from web_scrapper.prompts import JUDGE_PROMPT


def number_summaries(summaries: dict[str, str]) -> str:
    """Number the summaries so the judge can't see which model wrote them."""
    return "\n\n".join(
        f"Summary {i}:\n{summary}"
        for i, summary in enumerate(summaries.values(), start=1)
    )


def judge(text: str, summaries: dict[str, str]) -> str:
    user = f"Original text:\n{text[:MAX_CHARS]}\n\n{number_summaries(summaries)}"
    return "\n\n".join(ask(JUDGE_MODEL, JUDGE_PROMPT, user).split("\n\n"))
