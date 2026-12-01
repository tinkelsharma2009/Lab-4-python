import pandas as pd

n = int(input())

records = []

for i in range(n):
    category, value = input().split()
    records.append({
        "category": category,
        "value": value
    })

# Create DataFrame
df = pd.DataFrame(records)

# Convert values to numeric
df["value"] = pd.to_numeric(df["value"], errors="coerce")

# Count missing values
missing_count = df["value"].isna().sum()

# Replace missing values with category-wise mean
df["value"] = df.groupby("category")["value"].transform(
    lambda x: x.fillna(x.mean())
)

# Display missing values filled
print("Missing Values Filled:", missing_count)

# Calculate and display category averages
averages = df.groupby("category")["value"].mean().sort_index()

print("Category Averages:")
for category, average in averages.items():
    print(f"{category}: {average:.2f}")

# Save cleaned data
df.to_csv("cleaned_data.csv", index=False)
