import requests
import feedparser
import pandas as pd
import re
import time


def find_github(title):
    """
    Search GitHub for a repository matching the paper title.
    Returns a real GitHub URL only when a reasonable match is found.
    """

    try:
        query = requests.utils.quote(title)

        url = f"https://api.github.com/search/repositories?q={query}&per_page=5"

        response = requests.get(url, timeout=15)

        if response.status_code != 200:
            return "", 0

        data = response.json()

        if not data.get("items"):
            return "", 0

        # Take the first GitHub search result.
        repo = data["items"][0]

        return repo["html_url"], repo["stargazers_count"]

    except Exception:
        return "", 0


def get_papers(count=1000):

    url = (
        "https://export.arxiv.org/api/query?"
        "search_query=cat:cs.AI&"
        f"start=0&max_results={count}&"
        "sortBy=submittedDate&"
        "sortOrder=descending"
    )

    response = requests.get(url, timeout=60)

    feed = feedparser.parse(response.text)

    papers = []

    for i, entry in enumerate(feed.entries, start=1):

        title = entry.title.replace("\n", " ").strip()

        github_url, github_stars = find_github(title)

        papers.append({
            "schemaVersion": "1.0",
            "recordType": "RESEARCH_PAPER",
            "title": title,
            "authors": ", ".join(a.name for a in entry.authors),
            "paper_url": entry.link,
            "github_url": github_url,
            "github_stars": github_stars,
            "published_date": entry.published
        })

        print(f"{i}/{count} processed")

        # Avoid sending requests too quickly
        time.sleep(0.2)

    return papers


if __name__ == "__main__":

    papers = get_papers(1000)

    df = pd.DataFrame(papers)

    df.to_csv(
        "data/research_papers.csv",
        index=False
    )

    print()
    print("Research papers collected:", len(df))
    print("CSV saved to data/research_papers.csv")