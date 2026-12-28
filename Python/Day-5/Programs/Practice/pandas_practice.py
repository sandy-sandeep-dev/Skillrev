import pandas as pd

data = {
    "Name": ["Rahul", "Priya", "Arjun", "Neha", "Rahul"],
    "Marks": [85, 92, None, 78, 85],
    "City": ["Hyderabad", "Bangalore", "Chennai", None, "Hyderabad"]
}

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)

print("\nMissing Values:")
print(df.isnull().sum())

df = df.drop_duplicates()
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())
df["City"] = df["City"].fillna("Unknown")

print("\nStudents scoring above 80:")
print(df[df["Marks"] > 80])

print("\nSorted DataFrame:")
print(df.sort_values(by="Marks", ascending=False))

print("\nCleaned DataFrame:")
print(df)