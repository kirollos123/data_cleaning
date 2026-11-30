import pandas as pd

# Load extracted data
df = pd.read_json("data/samples/nyc_311_sample.json")

# Dataset overview
print("Dataset Shape:", df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

# Data Types
print("\nData Types:")
print(df.dtypes)

# Missing Values
missing_values = df.isnull().sum()

print("\nMissing Values per Column:")
print(missing_values)

print("\nTotal Missing Values:")
print(missing_values.sum())

# Missing Values Summary
missing_percentage = df.isnull().mean() * 100

missing_summary = pd.DataFrame({
    "Missing Count": missing_values,
    "Missing Percentage": missing_percentage.round(2)
})

missing_summary = missing_summary.sort_values(
    by="Missing Percentage",
    ascending=False
)

print("\n========== MISSING VALUES SUMMARY ==========")
print(missing_summary)

# Status vs Closed Date
print("\n========== STATUS VS CLOSED DATE ==========")

status_closed = pd.crosstab(
    df["status"],
    df["closed_date"].isnull(),
    margins=True
)

print(status_closed)
print("\n========== RESOLUTION FIELDS ANALYSIS ==========")

resolution_missing = pd.crosstab(
    df["status"],
    [
        df["resolution_description"].isnull(),
        df["resolution_action_updated_date"].isnull()
    ]
)

print(resolution_missing)
print("\n========== RESOLUTION FIELDS RELATIONSHIP ==========")

print(
    pd.crosstab(
        df["resolution_description"].isnull(),
        df["resolution_action_updated_date"].isnull(),
        margins=True
    )
)
