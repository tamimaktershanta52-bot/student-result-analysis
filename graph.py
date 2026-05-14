import pandas as pd
import matplotlib.pyplot as plt

# Load data
data = pd.read_csv("data.csv")

# Bar chart
plt.bar(data["Name"], data["Marks"])

# Labels
plt.xlabel("Students")
plt.ylabel("Marks")
plt.title("Student Marks Analysis")

# Show graph
plt.show()