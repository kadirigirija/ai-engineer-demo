from datasets import load_dataset
import pandas as pd
import uuid
from datetime import datetime, timezone

print("Loading startup dataset...")

dataset = load_dataset(
    "Yoav-omer/startups",
    split="train"
)

print("Total records:", len(dataset))

df = dataset.to_pandas()

print("Columns:")
print(df.columns.tolist())

# Keep first 1000 real records
df = df.head(1000)

output = pd.DataFrame()

output["id"] = [str(uuid.uuid4())[:8] for _ in range(len(df))]
output["schemaVersion"] = "1.0"
output["recordType"] = "STARTUP"

output["source.name"] = "Hugging Face - Yoav-omer/startups"
output["source.url"] = "https://huggingface.co/datasets/Yoav-omer/startups"

# Use available name column
if "name" in df.columns:
    output["entityName"] = df["name"]
elif "company_name" in df.columns:
    output["entityName"] = df["company_name"]
else:
    output["entityName"] = ""

# Employee count if available
if "employee_count" in df.columns:
    output["employeeCount"] = df["employee_count"]
elif "employees" in df.columns:
    output["employeeCount"] = df["employees"]
else:
    output["employeeCount"] = ""

output["collectedAt"] = datetime.now(timezone.utc).isoformat()

output.to_csv(
    "data/startups.csv",
    index=False
)

print("================================")
print("STARTUP FILE CREATED")
print("Records:", len(output))
print("File: data/startups.csv")
print("================================")