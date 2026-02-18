import pandas as pd

data = {
    "student_id": [101,102,103,101,102,103],
    "name": ["Arun","Bala","Charan","Arun","Bala","Charan"],
    "subject": ["Maths","Maths","Maths","Science","Science","Science"],
    "internal1": [45,30,80,60,40,88],
    "internal2": [50,35,85,55,42,90],
    "internal3": [40,25,78,65,38,92]
}

df = pd.DataFrame(data)

# Calculate average
df["average"] = (df["internal1"] + df["internal2"] + df["internal3"]) / 3

print("\n--- All Students ---")
print(df)

print("\n--- Weak Students ---")
print(df[df["average"] < 40])

print("\n--- Top Performers ---")
print(df.sort_values(by="average", ascending=False).head(5))

print("\n--- Subject Wise Average ---")
print(df.groupby("subject")["average"].mean())
