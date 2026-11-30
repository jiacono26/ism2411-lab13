# Self-Assessment
#
# 1. What a boolean filter does, in plain English:
# A boolean filter checks every row against a condition and gets a True
# or False for each one, then keeps only the rows that came back True.
# It is like asking the whole table one yes-or-no question per row -
# "is this row in the South?" - and building a smaller table out of
# just the yeses, without changing the original data.
#
# 2. Difference between df["revenue"] and df[["revenue"]]:
# df["revenue"] returns a Series - a single column of values with its
# index. df[["revenue"]] returns a DataFrame - a small table that
# happens to have one column - because the double brackets pass a list
# of column names. The distinction matters when a method expects a
# table instead of a single column, when you select several columns at
# once, or when later code treats the result as a DataFrame (for
# example saving it or adding columns to it).
#
# 3. Why choose pandas over Excel for this task:
# The most compelling reason is repeatability at scale: this script
# loads 5,000 orders and runs every filter, calculation, and export in
# seconds, and it will do exactly the same thing tomorrow on 50,000 or
# 500,000 rows with no extra clicking. In Excel the same work means
# manual filtering, formulas, and copy-pasting that have to be redone -
# and re-checked - every time the data changes.

import pandas as pd

# --- Exercise 1: Load it ---
df = pd.read_csv("data/retail_sales.csv")
print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# --- Exercise 2: Filter by region ---
south = df[df["region"] == "South"]
print(len(south))
print(south.head())

# --- Exercise 3: Top 5 by revenue ---
top5 = df.sort_values("revenue", ascending=False).head(5)
print(top5)

# --- Exercise 4: Two-condition filter ---
big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]
print(len(big_south))
print(big_south.head())

# --- Exercise 5: A new column ---
df["per_unit"] = df["revenue"] / df["quantity"]
print(df.head())
print(df["per_unit"].mean())

# --- Exercise 6: Unique values ---
print(df["region"].unique())
print(df["region"].value_counts())

# --- Exercise 7: Select columns ---
subset = df[["region", "product", "revenue"]]
print(subset.shape)

# --- Exercise 8: Save ---
df.to_csv("data/explored.csv", index=False)
print("Saved data/explored.csv")
