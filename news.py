import feedparser
import pandas as pd
import uuid
from datetime import datetime, timezone

feeds = [
    "https://news.google.com/rss/search?q=artificial+intelligence",
    "https://news.google.com/rss/search?q=machine+learning"
]

records = []

for feed_url in feeds:

    print("Reading:", feed_url)

    feed = feedparser.parse(feed_url)

    for item in feed.entries:

        records.append({
            "id": str(uuid.uuid4())[:8],
            "schemaVersion": "1.0",
            "recordType": "NEWS",
            "source.name": "Google News RSS",
            "source.url": getattr(item, "link", feed_url),
            "title": getattr(item, "title", ""),
            "published_date": getattr(
                item,
                "published",
                datetime.now(timezone.utc).isoformat()
            )
        })


df = pd.DataFrame(records)

df.to_csv(
    "data/news.csv",
    index=False
)

print("News collected:", len(df))
print("Saved: data/news.csv")