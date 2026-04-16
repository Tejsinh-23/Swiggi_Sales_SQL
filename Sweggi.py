import pandas as pd

# Sample data
data = {
    "Name": ["Tejas", "Rahul", "Aman", "Sneha"],
    "Age": [20, 21, 19, 22],
    "Marks": [85, 90, 78, 88]
}

# Create DataFrame
df = pd.DataFrame(data)

# Show basic analysis
print("Full Data:")
print(df)

print("\nTop 2 Students by Marks:")
print(df.sort_values(by="Marks", ascending=False).head(2))

print("\nAverage Marks:", df["Marks"].mean())
 