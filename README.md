# Hacker News Top Stories

An AI agent skill that retrieves the latest popular stories from Hacker News using the official Hacker News Firebase API.

**Available on Agensi:**  
https://www.agensi.io/skills/hacker-news-top-stories

<img width="1280" height="658" alt="Captura de pantalla (1573)" src="https://github.com/user-attachments/assets/c3374ee5-b7bd-4d60-b708-c6c2fe9c157d" />


## Features

- Retrieves current Hacker News top stories.
- Provides story titles and original article links.
- Includes author usernames.
- Reports popularity scores and comment counts.
- Provides publication timestamps in UTC.
- Supports between 1 and 30 stories per request.
- Returns structured JSON output.

## Requirements

- Python 3.8 or newer.
- Internet connection.
- No third-party Python packages.
- No Hacker News API key or account.

## Run locally

From the repository root:

```bash
py -3 hacker-news-top-stories/scripts/run.py --limit 5
```

On systems using Python directly:

```bash
python3 hacker-news-top-stories/scripts/run.py --limit 5
```

The script prints JSON to standard output and sends errors to standard error.

## Data source

The skill uses the official public Hacker News Firebase API:

https://github.com/HackerNews/API

## Technical implementation

- Python
- urllib
- concurrent.futures
- JSON
- datetime

## Agensi integration

The skill includes a `SKILL.md` file and a bundled Python script. AI agents retrieve the skill instructions and execute the script in their available local execution environment.

The package does not require a separately hosted backend.

## Limitations

- Retrieves story metadata, not full external article content.
- Scores and comment counts can change.
- Results represent a snapshot at retrieval time.

## Author

Angel Fernández

GitHub: https://github.com/AngelLisandro2024

Agensi: https://www.agensi.io/skills/hacker-news-top-stories
