# Web Scrapper

A command-line tool that summarizes any website. It sends the page's text to two or more LLMs through [OpenRouter](https://openrouter.ai), then asks another LLM to judge which summary is best.

## Requirements

- [uv](https://docs.astral.sh/uv/getting-started/installation/), which also installs Python 3.12 if you don't have it
- An [OpenRouter API key](https://openrouter.ai/keys), with credits if you use paid models (the default setup does)

## Setup

1. Clone the repository and open the folder:

   ```sh
   git clone <repository-url>
   cd Web_Scrapper
   ```

2. Install the dependencies:

   ```sh
   uv sync
   ```

3. Create a file named `.env` in the project root and add your key:

   ```
   OPENROUTER_API_KEY=your-key-here
   ```

   Git ignores `.env`. Never commit your key.

## Usage

```sh
uv run web-scrapper <url>
```

For example:

```sh
uv run web-scrapper https://en.wikipedia.org/wiki/Web_scraping
```

The output shows a summary from each model, followed by the judge's scores for accuracy, coverage and clarity, and the winner.

You don't need to activate the virtual environment, because `uv run` uses it automatically.

## Commands

| Command | What it does |
|---|---|
| `uv sync` | Installs the dependencies |
| `uv run web-scrapper <url>` | Summarizes a website and judges the summaries |
| `uv run pytest` | Runs the tests (no API key needed) |
| `uv add <package>` | Adds a dependency |

## Configuration

Change these settings in `src/web_scrapper/config.py`:

| Setting | What it controls |
|---|---|
| `MODELS` | Models that write the summaries. The judge needs at least two summaries. |
| `JUDGE_MODEL` | Model that scores the summaries. Use one that isn't in `MODELS`. |
| `MAX_CHARS` | Maximum number of page characters sent to each model |
| `REQUEST_TIMEOUT` | Seconds to wait for the website to respond |

Model IDs are listed at [openrouter.ai/models](https://openrouter.ai/models). The prompts are in `src/web_scrapper/prompts.py`.

## Project structure

```
src/web_scrapper/
├── cli.py          # Entry point: reads the URL and prints the results
├── config.py       # Models and settings
├── prompts.py      # System prompts
├── scraper.py      # Downloads a page and extracts its text
├── llm.py          # Sends requests to OpenRouter
├── summarizer.py   # Summarizes the text
└── judge.py        # Compares the summaries
tests/              # Automated tests
```

## Troubleshooting

| Problem | Likely cause |
|---|---|
| `KeyError: 'OPENROUTER_API_KEY'` | `.env` is missing, or isn't in the project root |
| `IndexError: list index out of range` | No URL was given |
| Error `401` from OpenRouter | The API key is wrong |
| Error `402` from OpenRouter | The account needs credits |
| Error `429` from OpenRouter | Rate limit reached, which is common with free models |
| Error `403` while fetching the page | The website blocks scrapers |
| Very short or empty summary | The page loads its content with JavaScript, which this tool can't run |
