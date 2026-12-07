
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Read number of records
n = int(input())

# Read sales records
records = []

for i in range(n):
    product, category, quantity, price = input().split()

    records.append({
        "Product": product,
        "Category": category,
        "Quantity": int(quantity),
        "Price": float(price)
    })

# Create DataFrame
df = pd.DataFrame(records)

# Calculate revenue
df["Revenue"] = df["Quantity"] * df["Price"]

# Display total revenue
total_revenue = df["Revenue"].sum()
print("Total Revenue:", f"{total_revenue:.2f}")

# Calculate product-wise revenue
product_revenue = df.groupby("Product")["Revenue"].sum()

# Find highest revenue product
top_product = sorted(
    product_revenue.items(),
    key=lambda x: (-x[1], x[0])
)[0]

print("Top Product:", top_product[0], f"{top_product[1]:.2f}")

# Calculate category-wise revenue
category_summary = (
    df.groupby("Category")["Revenue"]
    .sum()
    .sort_index()
)

print("Category-wise Revenue:")

for category, revenue in category_summary.items():
    print(category, f"{revenue:.2f}")

# Save category report
category_summary.to_csv(
    "category_report.csv",
    header=["Revenue"]
)

# Create Seaborn bar chart
plt.figure(figsize=(8, 5))
sns.barplot(
    x=category_summary.index,
    y=category_summary.values
)

plt.title("Category-wise Sales Revenue")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("category_sales.png")
plt.close()

print("Report saved to category_report.csv")
print("Chart saved to category_sales.png")

