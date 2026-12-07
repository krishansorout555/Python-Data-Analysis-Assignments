
import pandas as pd

# Read number of records
n = int(input())

# Read category and value
records = []

for i in range(n):
    category, value = input().split()

    if value == "NA":
        value = None
    else:
        value = float(value)

    records.append({
        "Category": category,
        "Value": value
    })

# Create DataFrame
df = pd.DataFrame(records)

# Count missing values
missing_count = df["Value"].isna().sum()

# Fill missing values with category mean
df["Value"] = df.groupby("Category")["Value"].transform(
    lambda x: x.fillna(x.mean())
)

# Display missing values filled
print("Missing Values Filled:", missing_count)

# Calculate category-wise average
summary = df.groupby("Category")["Value"].mean().sort_index()

print("Category Averages:")

for category, average in summary.items():
    print(category, f"{average:.2f}")

# Save cleaned data
df.to_csv("cleaned_data.csv", index=False)

print("Cleaned data saved to cleaned_data.csv")
