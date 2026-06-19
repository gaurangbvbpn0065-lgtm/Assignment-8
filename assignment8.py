import pandas as pd

# ==========================================
# 1. Convert a series of date-strings to a timeseries
# ==========================================

print("1. Date String to TimeSeries")

date_series = pd.Series([
    "2024-01-10",
    "2024-02-15",
    "2024-03-20",
    "2024-04-25"
])

timeseries = pd.to_datetime(date_series)

print(timeseries)

# ==========================================
# 2. Merge and Join Operations
# ==========================================

print("\n2. Merge and Join Operations")

# Create DataFrames

df1 = pd.DataFrame({
    "ID": [1, 2, 3, 4],
    "Name": ["Alice", "Bob", "Charlie", "David"]
})

df2 = pd.DataFrame({
    "ID": [2, 3, 4, 5],
    "Marks": [85, 90, 88, 95]
})

print("\ndf1")
print(df1)

print("\ndf2")
print(df2)

# --------------------------
# Inner Merge
# --------------------------

print("\nInner Merge")

inner_merge = pd.merge(df1, df2, on="ID", how="inner")
print(inner_merge)

# --------------------------
# Left Join
# --------------------------

print("\nLeft Join")

left_join = pd.merge(df1, df2, on="ID", how="left")
print(left_join)

print("\nExplanation:")
print("All rows from df1 are kept.")
print("If no matching ID exists in df2, the Marks column contains NaN.")

# --------------------------
# Right Join
# --------------------------

print("\nRight Join")

right_join = pd.merge(df1, df2, on="ID", how="right")
print(right_join)

# --------------------------
# Index-Based Join
# --------------------------

print("\nIndex-Based Join")

df1_index = df1.set_index("ID")
df2_index = df2.set_index("ID")

index_join = df1_index.join(df2_index, how="left")

print(index_join)

print("\nComparison:")
print("pd.merge() joins using columns.")
print("df.join() joins using indexes by default.")

# ==========================================
# 3. Concatenate and Merge
# ==========================================

print("\n3. Concatenate and Merge")

df3 = pd.DataFrame({
    "ID": [1, 2],
    "City": ["Delhi", "Mumbai"]
})

df4 = pd.DataFrame({
    "ID": [3, 4],
    "City": ["Pune", "Jaipur"]
})

df5 = pd.DataFrame({
    "ID": [1, 2, 3, 4],
    "Country": ["India", "India", "India", "India"]
})

print("\ndf3")
print(df3)

print("\ndf4")
print(df4)

print("\ndf5")
print(df5)

# Vertical Concatenation

concat_df = pd.concat([df3, df4], ignore_index=True)

print("\nVertically Concatenated DataFrame")
print(concat_df)

# Merge with Third DataFrame

final_merge = pd.merge(concat_df, df5, on="ID", how="inner")

print("\nMerged with Third DataFrame")
print(final_merge)

# ==========================================
# join() vs merge()
# ==========================================

print("\n4. Difference between join() and merge()")

print("""
merge():
- Used to combine DataFrames based on one or more common columns.
- Supports inner, left, right, and outer joins.
- More flexible for SQL-like operations.

join():
- Primarily joins DataFrames using their indexes.
- Simpler syntax for index-based joins.
- Can also perform left, right, inner, and outer joins using indexes.
""")