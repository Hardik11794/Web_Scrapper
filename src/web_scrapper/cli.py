import sys

from dotenv import load_dotenv

from web_scrapper.config import JUDGE_MODEL, MODELS
from web_scrapper.judge import judge
from web_scrapper.scraper import fetch_website
from web_scrapper.summarizer import summarize


def main() -> None:
    load_dotenv()
    url = sys.argv[1]
    text = fetch_website(url)

    summaries = {}
    for model in MODELS:
        print(f"\n===== {model} =====\n")
        try:
            summaries[model] = summarize(text, model)
            print(summaries[model])
        except Exception as e:
            print(f"Error summarizing with {model}: {e}")

    if len(summaries) < 2:
        print("\nNeed at least two summaries to judge.")
        return

    print(f"\n===== Judge: {JUDGE_MODEL} =====\n")
    for i, model in enumerate(summaries, start=1):
        print(f"Summary {i} = {model}")
    print("\n")
    print(judge(text, summaries))
