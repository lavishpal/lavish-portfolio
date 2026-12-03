"""Refresh the public merged PR snapshot, then run python3 -B build.py.

No authentication required. If GitHub rate-limits requests, retry after reset.
"""
import json
from pathlib import Path
from urllib.request import urlopen

DATA = Path(__file__).with_name("contributions.json")
SEARCH = ("https://api.github.com/search/issues?q=author%3Alavishpal+is%3Apr+is%3Amerged"
          "&sort=created&order=asc&per_page=25")


def collect():
    records = {}
    seen = set()
    total = None
    page = 1
    while True:
        with urlopen(f"{SEARCH}&page={page}", timeout=30) as response:
            batch = json.load(response)
            has_next = 'rel="next"' in response.headers.get("Link", "")
        if total is None:
            total = batch["total_count"]
        if batch["incomplete_results"] or total != batch["total_count"] or total > 1000:
            raise ValueError("Incomplete or changing GitHub search. Snapshot retained.")
        for item in batch["items"]:
            repo = item["repository_url"].removeprefix("https://api.github.com/repos/")
            number = item["number"]
            pr = item["pull_request"]
            url = f"https://github.com/{repo}/pull/{number}"
            if (item["state"] != "closed"
                    or not pr.get("merged_at") or item["html_url"] != url
                    or pr["html_url"] != url or url in seen):
                raise ValueError(f"Unverified or repeated search result: {url}")
            seen.add(url)
            if item["user"]["login"].lower() != "lavishpal":
                print(f"Excluded {url}: GitHub lists author {item['user']['login']}.")
                continue
            records[url] = dict(repo=repo, number=number, title=item["title"], url=url,
                                status="Merged", merged_at=pr["merged_at"])
        if not has_next:
            break
        page += 1
    if len(seen) != total:
        raise ValueError(f"Expected {total} unique PRs, received {len(seen)}.")
    print(f"Verified {len(records)} authored PRs from {total} results across {page} search pages.")
    return records


def refresh():
    records = collect()
    data = json.loads(DATA.read_text())
    for highlight in data["contributions"]:
        highlight.update(records.pop(highlight["url"]))
    data["directory"] = sorted(records.values(), key=lambda pr: pr["merged_at"], reverse=True)
    temporary = DATA.with_suffix(".json.tmp")
    temporary.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    temporary.replace(DATA)


if __name__ == "__main__":
    refresh()
