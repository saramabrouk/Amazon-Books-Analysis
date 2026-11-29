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
plt.savefig("visualizations/books_by_genre.png")
plt.show()

# Calculate average rating by genre
average_ratings = books.groupby("Genre")["User Rating"].mean()

# Create a bar chart
plt.figure(figsize=(8, 5))
average_ratings.plot(kind="bar")

# Add title and labels
plt.title("Average User Rating by Genre")
plt.xlabel("Genre")
plt.ylabel("Average User Rating")

# Set the y-axis range
plt.ylim(0, 5)

# Save the chart
plt.tight_layout()
plt.savefig("visualizations/average_rating_by_genre.png")

# Display the chart
plt.show()

# Count the number of books for each author
author_counts = books["Author"].value_counts()

# Select the top 10 authors
top_10_authors = author_counts.head(10)

# Create a horizontal bar chart
plt.figure(figsize=(10, 6))
top_10_authors.sort_values().plot(kind="barh")

# Add title and labels
plt.title("Top 10 Authors with the Most Bestselling Books")
plt.xlabel("Number of Books")
plt.ylabel("Author")

# Save the chart
plt.tight_layout()
plt.savefig("visualizations/top_10_authors.png")

# Display the chart
plt.show()

# Calculate average price by genre
average_prices = books.groupby("Genre")["Price"].mean()

# Create a bar chart
plt.figure(figsize=(8, 5))
average_prices.plot(kind="bar")

# Add title and labels
plt.title("Average Book Price by Genre")
plt.xlabel("Genre")
plt.ylabel("Average Price ($)")

# Save the chart
plt.tight_layout()
plt.savefig("visualizations/average_price_by_genre.png")

# Display the chart
plt.show()

# Create a histogram of book prices
plt.figure(figsize=(8, 5))
plt.hist(books["Price"], bins=15, edgecolor="black")

# Add title and labels
plt.title("Distribution of Amazon Bestselling Book Prices")
plt.xlabel("Book Price ($)")
plt.ylabel("Number of Books")

# Save the chart
plt.tight_layout()
plt.savefig("visualizations/book_price_distribution.png")

# Display the chart
plt.show()

# Create a scatter plot of book price vs. user rating
plt.figure(figsize=(8, 5))
plt.scatter(books["Price"], books["User Rating"], alpha=0.5)

# Add title and labels
plt.title("Relationship Between Book Price and User Rating")
plt.xlabel("Book Price ($)")
plt.ylabel("User Rating")

# Save the chart
plt.tight_layout()
plt.savefig("visualizations/price_vs_rating.png")

# Display the chart
plt.show()

# Calculate average user rating for each year
yearly_ratings = books.groupby("Year")["User Rating"].mean()

# Create a line chart
plt.figure(figsize=(10, 5))
plt.plot(yearly_ratings.index, yearly_ratings.values, marker="o")

# Add title and labels
plt.title("Average User Rating Over Time")
plt.xlabel("Year")
plt.ylabel("Average User Rating")

# Save the chart
plt.tight_layout()
plt.savefig("visualizations/average_rating_over_time.png")

# Display the chart
plt.show()