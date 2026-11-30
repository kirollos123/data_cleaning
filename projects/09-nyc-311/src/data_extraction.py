
import requests
import json
from pathlib import Path
API_URL = "https://data.cityofnewyork.us/resource/erm2-nwe9.json"

params = {
    "$limit": 1000,
    "$order": "created_date DESC"
}

response = requests.get(
    API_URL,
    params=params,
    timeout=30
)

response.raise_for_status()

data = response.json()
# Define the output file path
output_path = Path("data/samples/nyc_311_sample.json")

# Save the extracted data as JSON
with output_path.open("w", encoding="utf-8") as file:
    json.dump(data, file, ensure_ascii=False, indent=2)

print("Sample saved successfully!")
print("File path:", output_path)
print("File size:", output_path.stat().st_size, "bytes")

print("Number of records:", len(data))
print("First record:", data[0])
# Inspect missing values
