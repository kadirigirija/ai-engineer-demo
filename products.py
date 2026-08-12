from datasets import load_dataset
import pandas as pd
import uuid
from datetime import datetime, timezone

print("Loading product dataset...")

dataset = load_dataset(
    "joylarkin/2026AIMarketMaps",
    split="train"
)

df = dataset.to_pandas()

print("Total records:", len(df))
print("Columns:", df.columns.tolist())

df = df.head(1000)

output = pd.DataFrame()

output["id"] = [str(uuid.uuid4())[:8] for _ in range(len(df))]
output["schemaVersion"] = "1.0"
output["recordType"] = "PRODUCT"

output["source.name"] = "Hugging Face - 2026 AI Market Maps"
output["source.url"] = "https://huggingface.co/datasets/joylarkin/2026AIMarketMaps"

# Try to find product/company name
if "name" in df.columns:
    output["name"] = df["name"]
elif "company_name" in df.columns:
    output["name"] = df["company_name"]
else:
    output["name"] = ""

# Try to find URL
if "website" in df.columns:
    output["url"] = df["website"]
elif "url" in df.columns:
    output["url"] = df["url"]
else:
    output["url"] = ""

output["collectedAt"] = datetime.now(timezone.utc).isoformat()

output.to_csv(
    "data/products.csv",
    index=False
)

print("================================")
print("PRODUCT FILE CREATED")
print("Records:", len(output))
print("File: data/products.csv")
print("================================")