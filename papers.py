import requests
import feedparser
import pandas as pd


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

    for entry in feed.entries:

        papers.append({
            "schemaVersion": "1.0",
            "recordType": "RESEARCH_PAPER",
            "title": entry.title.replace("\n", " ").strip(),
            "authors": ", ".join(a.name for a in entry.authors),
            "paper_url": entry.link,
            "github_url": "",
            "github_stars": 0,
            "published_date": entry.published
        })

    return papers


if __name__ == "__main__":

    papers = get_papers(1000)

    df = pd.DataFrame(papers)

    df.to_csv(
        "data/research_papers.csv",
        index=False
    )

    print("Research papers collected:", len(df))