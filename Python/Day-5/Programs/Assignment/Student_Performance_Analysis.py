import pandas as pd

data = {
    "Roll_No": [101, 102, 103, 104, 105, 105],
    "Name": ["Rahul", "Priya", "Arjun", "Neha", "Kiran", "Kiran"],
    "Python": [85, 92, 78, None, 88, 88],
    "Maths": [90, 95, 82, 75, None, None],
    "Science": [88, 91, 80, 79, 90, 90]
}

df = pd.DataFrame(data)

print("Original Student Records:")
print(df)

df = df.drop_duplicates()

subjects = ["Python", "Maths", "Science"]
df[subjects] = df[subjects].fillna(df[subjects].mean())

df["Average"] = df[subjects].mean(axis=1)

df["Result"] = df["Average"].apply(
    lambda marks: "Pass" if marks >= 40 else "Fail"
)

print("\nCleaned Student Records:")
print(df)

print("\nStudents with Average Above 85:")
print(df[df["Average"] > 85])

print("\nStudent Ranking:")
print(df.sort_values(by="Average", ascending=False))

print("\nClass Statistics:")
print("Class Average:", df["Average"].mean())
print("Highest Average:", df["Average"].max())
print("Lowest Average:", df["Average"].min())