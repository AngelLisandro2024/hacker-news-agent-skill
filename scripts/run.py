
import argparse
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from html import unescape
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


API_BASE = "https://hacker-news.firebaseio.com/v0/"
USER_AGENT = "TechRadarAgentSkill/1.0"


def get_json(url):
    """Make an HTTP request and return the JSON response."""

    request = Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "application/json"
        }
    )

    with urlopen(request, timeout=15) as response:
        if response.status != 200:
            raise RuntimeError(
                f"HTTP error: {response.status}"
            )

        return json.loads(response.read().decode("utf-8"))


def fetch_story(story_id):
    """Retrieve one story from the Hacker News API."""

    try:
        item = get_json(
            f"{API_BASE}item/{story_id}.json"
        )

        if not isinstance(item, dict):
            return None

        if item.get("deleted") or item.get("dead"):
            return None

        if item.get("type") != "story":
            return None

        title = item.get("title")

        if not title:
            return None

        timestamp = item.get("time")

        published_at = None

        if timestamp:
            published_at = datetime.fromtimestamp(
                timestamp,
                tz=timezone.utc
            ).isoformat()

        return {
            "id": item.get("id", story_id),
            "title": unescape(title),
            "url": item.get("url") or (
                f"https://news.ycombinator.com/item?id={story_id}"
            ),
            "score": item.get("score", 0),
            "author": item.get("by", "Unknown"),
            "comments": item.get("descendants", 0),
            "published_at": published_at
        }

    except (HTTPError, URLError, TimeoutError, OSError, ValueError):
        return None


def fetch_hacker_news(limit=10):
    """Retrieve the top stories from Hacker News."""

    story_ids = get_json(
        f"{API_BASE}topstories.json"
    )

    if not isinstance(story_ids, list):
        raise RuntimeError("Invalid response from Hacker News API.")

    stories = []

    # Process IDs in batches to avoid unnecessary requests.
    batch_size = 10

    for start in range(0, len(story_ids), batch_size):

        batch_ids = story_ids[start:start + batch_size]

        with ThreadPoolExecutor(
            max_workers=min(10, len(batch_ids))
        ) as executor:

            batch_results = list(
                executor.map(fetch_story, batch_ids)
            )

        stories.extend(
            story for story in batch_results
            if story is not None
        )

        if len(stories) >= limit:
            break

    return stories[:limit]


def main():

    parser = argparse.ArgumentParser(
        description=(
            "Retrieve top technology stories "
            "from Hacker News."
        )
    )

    parser.add_argument(
        "--limit",
        type=int,
        default=10,
        help="Number of stories to retrieve (1-30)."
    )

    args = parser.parse_args()

    if not 1 <= args.limit <= 30:
        parser.error("--limit must be between 1 and 30.")

    try:

        stories = fetch_hacker_news(args.limit)

        if not stories:
            raise RuntimeError(
                "No stories could be retrieved from Hacker News."
            )

        result = {
            "source": "Hacker News",
            "method": "Official Firebase API",
            "fetched_at": datetime.now(
                timezone.utc
            ).isoformat(),
            "count": len(stories),
            "stories": stories
        }

        # Keep stdout exclusively for machine-readable JSON.
        print(
            json.dumps(
                result,
                ensure_ascii=False,
                indent=2
            )
        )

    except Exception as error:

        print(
            f"Error: {error}",
            file=sys.stderr
        )

        sys.exit(1)


if __name__ == "__main__":
    main()
