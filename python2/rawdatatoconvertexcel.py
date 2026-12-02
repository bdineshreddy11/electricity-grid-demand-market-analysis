import json
import pandas as pd
from pathlib import Path

input_path = Path(r"D:\electricity-grid-demand-market-analysis\Data\Raw\raw_mongodb_backup_20261116_175829.json")
excel_output = input_path.with_suffix(".xlsx")

with open(input_path, "r", encoding="utf-8") as f:
    raw_data = json.load(f)

# Ensure data is a list of records
if isinstance(raw_data, dict):
    raw_data = raw_data.get("data", [raw_data])

# Flatten nested JSON (handles both flat records and nested 'states' arrays)
if raw_data and isinstance(raw_data[0], dict) and "states" in raw_data[0]:
    meta_cols = [k for k in raw_data[0].keys() if k != "states"]
    df = pd.json_normalize(raw_data, record_path="states", meta=meta_cols, errors="ignore")
else:
    df = pd.json_normalize(raw_data)

# Clean MongoDB Extended JSON wrappers (e.g., _id.$oid -> _id, timestamp.$date -> timestamp)
df.columns = [col.replace(".$oid", "").replace(".$date", "") for col in df.columns]

df.to_excel(excel_output, index=False)

print(f"Converted {len(df)} rows successfully!")
print(f"Excel saved to: {excel_output}")