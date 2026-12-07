
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Read number of records
n = int(input())

# Read sales records
records = []

for i in range(n):
    label, sales = input().split()

    records.append({
        "Label": label,
        "Sales": float(sales)
    })

# Create DataFrame
df = pd.DataFrame(records)

# Calculate total sales
total_sales = df["Sales"].sum()

# Find highest sales (first record wins ties)
top_index = df["Sales"].idxmax()
top_label = df.loc[top_index, "Label"]

print("Total Sales:", f"{total_sales:.2f}")
print("Highest Sales:", top_label)

# Matplotlib line chart
plt.figure(figsize=(8, 5))
plt.plot(df["Label"], df["Sales"], marker="o")
plt.title("Sales Line Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_line.png")
plt.close()

# Seaborn bar chart
plt.figure(figsize=(8, 5))
sns.barplot(data=df, x="Label", y="Sales")
plt.title("Sales Bar Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("sales_bar.png")
plt.close()

print("Charts saved successfully")
