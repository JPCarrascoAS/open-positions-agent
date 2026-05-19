# Web Scraping — AssureSoft Job Requirements Analyzer

CLI tool that scrapes open positions from [AssureSoft careers](https://www.assuresoft.com/careers/open-positions), extracts **Requirements** and **Responsibilities** from each posting, and uses [Groq](https://groq.com/) (Llama 3.3 70B) to answer natural-language questions about the collected data.

## Features

- Scrapes the careers listing and each job detail page
- Parses bullet lists under **Requirements** and **Responsibilities** (including extra lists such as “Nice to Have” under Requirements)
- Skips footer content inside `div.content-conclusion` (About us, What sets us apart, etc.)
- Sends structured JSON to an LLM with a fixed analyst skill prompt (no hallucination rules in `src/skills/technology_analyst.txt`)

## Requirements

- Python 3.10+
- A [Groq API key](https://console.groq.com/)

## Installation

Clone the repository and create a virtual environment from the project root:

```bash
cd web-scrapping
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install groq python-dotenv beautifulsoup4 requests
```

Copy the environment template and set your API key:

```bash
cp .env.example .env
```

Edit `.env`:

```env
GROQ_API_KEY=your_groq_api_key_here
```

## Usage

Run all commands from the **project root** (`web-scrapping`), not from inside `src/`.

### Analyze job requirements

```bash
python -m src analyze -m "Give me a top 5 of the most required skills for Full Stack Developer roles."
```

Short form:

```bash
python -m src analyze -m "Which roles mention Kubernetes?"
```

### Help

```bash
python -m src --help
python -m src analyze --help
```

### What happens when you run `analyze`

1. Fetches the open positions list from AssureSoft
2. Visits each job URL and extracts requirements and responsibilities
3. Prints progress (`Fetching Assuresoft Open Positions...`, numbered titles)
4. Sends the JSON payload and your question to Groq
5. Prints the model’s answer to stdout

## Project structure

```
web-scrapping/
├── .env.example              # Template for GROQ_API_KEY
├── README.md
└── src/
    ├── __main__.py           # CLI entry point
    ├── scrap_requirements.py # Web scraping and HTML parsing
    ├── requirements_analyzer.py
    ├── groq_service.py       # Groq API client
    └── skills/
        └── technology_analyst.txt   # System prompt for the LLM
```

## Scraped data format

Each job is a JSON object with this shape:

```json
{
  "title": "Senior DevOps Engineer",
  "url": "/careers/open-positions/jobs/e_board/4666927006",
  "requirements": ["5+ years of experience...", "..."],
  "responsibilities": ["Fulfill onboarding-related...", "..."]
}
```

The analyzer receives a **list** of these objects.

## Configuration

| Variable        | Location   | Description                          |
|----------------|------------|--------------------------------------|
| `GROQ_API_KEY` | `.env`     | Groq API authentication              |

The default LLM skill file is `technology_analyst` (`src/skills/technology_analyst.txt`). To use another skill, change the `skill` argument when constructing `GroqService` in code.

## Limitations

- **Static HTML only** — Pages built entirely in the browser without server-rendered content may not expose `div.job-content`; those postings are skipped with a console message.
- **AssureSoft markup** — Parsing assumes `h3` sections and `ul > li` lists as on the current careers site; site changes may require updates to `scrap_requirements.py`.
- **Context size** — All scraped jobs are sent in one request; very large listings may approach model context limits.

## License

Internal / educational use unless otherwise specified by the repository owner.
