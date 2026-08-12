import feedparser
import pandas as pd
from datetime import datetime, timezone
import uuid

feeds = [
    "https://remoteok.com/remote-jobs.rss",
    "https://weworkremotely.com/remote-jobs.rss"
]

records = []

for feed_url in feeds:

    print("Reading:", feed_url)

    feed = feedparser.parse(feed_url)

    for item in feed.entries:

        published = getattr(
            item,
            "published",
            datetime.now(timezone.utc).isoformat()
        )

        records.append({
            "id": str(uuid.uuid4())[:8],
            "schemaVersion": "1.0",
            "recordType": "JOB",
            "source.name": feed_url.split("/")[2],
            "source.url": getattr(item, "link", feed_url),
            "title": getattr(item, "title", ""),
            "company": "",
            "location": "",
            "published_date": published
        })


df = pd.DataFrame(records)

df.to_csv(
    "data/jobs.csv",
    index=False
)

print("Jobs collected:", len(df))
print("Saved: data/jobs.csv")