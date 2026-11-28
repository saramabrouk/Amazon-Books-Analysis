import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
books = pd.read_csv("data/amazon_bestsellers.csv")

# Count books by genre
genre_counts = books["Genre"].value_counts()

# Create a bar chart
plt.figure(figsize=(8, 5))
genre_counts.plot(kind="bar")

# Add title and labels
plt.title("Number of Bestselling Books by Genre")
plt.xlabel("Genre")
plt.ylabel("Number of Books")

# Display the chart
plt.tight_layout()
plt.show()