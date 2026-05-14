import pandas as pd

# Load CSV file
data = pd.read_csv("data.csv")

# Show full data
print("Student Data:")
print(data)

# Average marks
average = data["Marks"].mean()
print("\nAverage Marks:", average)

# Highest marks
topper = data.loc[data["Marks"].idxmax()]
print("\nTopper:")
print(topper)

# Failed students
failed = data[data["Marks"] < 50]
print("\nFailed Students:")
print(failed)