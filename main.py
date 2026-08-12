from papers import get_papers
from entities import resolve
import pandas as pd


print("=" * 50)
print("AI DATA INTELLIGENCE PIPELINE")
print("=" * 50)


print("\nCollecting research papers...")

papers = get_papers(1000)

df = pd.DataFrame(papers)

print("Papers collected:", len(df))


print("\nTesting entity resolution...")

test_names = [
    "OpenAI",
    "Open AI",
    "OpenAI, Inc.",
    "Anthropic"
]

for name in test_names:

    print(
        name,
        "->",
        resolve(name)
    )


df.to_csv(
    "data/research_papers.csv",
    index=False
)


print("\nPipeline completed successfully!")