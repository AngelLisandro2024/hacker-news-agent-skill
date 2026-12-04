
---
name: hacker-news-top-stories
description: Retrieves current top stories from Hacker News, including titles, original links, scores, authors, comments and publication dates.
summary: Discover the latest technology news and developer discussions using live Hacker News data.
version: "1.0.0"
tags:
  - hacker-news
  - technology
  - developer-tools
  - programming
keywords:
  - Hacker News
  - technology news
  - top stories
  - programming
  - developer discussions
use_cases:
  - Create daily technology news briefings
  - Discover trending developer discussions
  - Monitor popular stories and their scores
  - Gather links for technology newsletters
---

# Hacker News Top Stories

Retrieve current top stories from Hacker News and present their information in a clear, organized format.

## When to use this skill

Use this skill when the user asks to:

- Find the latest popular stories on Hacker News.
- Discover trending technology and programming discussions.
- Identify authors and track story popularity.
- Check comment counts on technology discussions.
- Prepare a technology news briefing.

## Requirements

- Python 3.8 or newer.
- Internet access.
- Terminal or shell execution.
- No API keys.
- No third-party Python packages.
- No Hacker News account required.

## Available files

This skill includes the following Python script:

- `scripts/run.py`: Retrieves Hacker News stories and returns structured JSON.

Use the bundled script as provided. Do not recreate its functionality.

## Execution instructions

To execute this skill:

1. Retrieve the complete `scripts/run.py` file from the loaded skill package. If the file is not already available, use Agensi's `get_skill` file retrieval mechanism to obtain it.
2. Write the complete script contents unchanged to a temporary Python file in the execution environment.
3. Execute the temporary script using the available Python interpreter and terminal.
4. Pass the requested number of stories using the `--limit` argument.
5. Capture the standard output and parse the resulting JSON.
6. Present the retrieved information in a readable format.
7. Remove the temporary script after execution.

Example command:

```bash
python <temporary-script-path> --limit 10
```

Use the available Python interpreter. Depending on the operating system, this may be `python`, `python3` or `py`.

Never rewrite, shorten, recreate or modify the bundled Python script.

Never save the bundled script inside the buyer's project.

### Story limit

The script supports:

- Default: 10 stories.
- Minimum: 1 story.
- Maximum: 30 stories.

If the user requests a specific number, use that number within the supported range.

If no number is specified, retrieve 10 stories.

## Data source

This skill uses the official public Hacker News Firebase API.

It makes HTTP GET requests to:

- `https://hacker-news.firebaseio.com/v0/topstories.json`
- `https://hacker-news.firebaseio.com/v0/item/{id}.json`

The first endpoint provides the current top-story identifiers.

The second endpoint provides the metadata for each individual story.

No authentication, API key or external account is required.

The script retrieves publicly available Hacker News information only.

It does not access private user data, upload user files or download external article contents.

## Output format

The script returns a JSON object containing:

- `source`: Data source.
- `method`: Retrieval method.
- `fetched_at`: Retrieval timestamp in UTC.
- `count`: Number of retrieved stories.
- `stories`: Array containing the retrieved stories.

Each story includes:

- `id`: Hacker News story identifier.
- `title`: Story title.
- `url`: Original article URL or Hacker News discussion URL.
- `score`: Current story score.
- `author`: Hacker News username.
- `comments`: Number of comments.
- `published_at`: Publication timestamp in UTC.

## Response guidelines

After executing the script:

1. Parse the JSON output.
2. Present the stories in a readable table or numbered list.
3. Include the title, author, score, comment count and original link.
4. Include the publication timestamp when available.
5. Mention the retrieval date and time in UTC.
6. Preserve the original article URLs.
7. Never invent missing information.
8. Clearly identify unavailable information.
9. Explain execution errors instead of fabricating results.
10. Distinguish current data from historical information.

## Example user requests

- Get the top 10 Hacker News stories right now.
- Show me the 5 most popular technology discussions.
- Find 20 trending stories and identify their authors.
- Prepare a daily Hacker News briefing.
- Show me the most discussed programming stories.

## Limitations

- Results come from the Hacker News top-stories ranking.
- Scores and comment counts may change after retrieval.
- Some stories may not have an external article URL.
- Article contents are not retrieved.
- The skill does not generate full article summaries.
- Results may contain fewer stories than requested if some API requests fail or return unavailable items.
- Results represent a snapshot at the time of execution.
