
import pandas as pd

# Load the dataset
books = pd.read_csv("data/amazon_bestsellers.csv")

# Display first 5 rows
print("FIRST 5 ROWS:")
print(books.head())

# Display last 5 rows
print("\nLAST 5 ROWS:")
print(books.tail())

# Dataset dimensions
print("\nDATASET SHAPE:")
print(books.shape)

# Column names
print("\nCOLUMN NAMES:")
print(books.columns)

# Dataset information
print("\nDATASET INFORMATION:")
books.info()

# Statistical summary
print("\nSTATISTICAL SUMMARY:")
print(books.describe())

print(books["User Rating"].mean())

print("Average:", books["User Rating"].mean())

print("Maximum:", books["User Rating"].max())

print("Minimum:", books["User Rating"].min())

print("Total books:", len(books))

# Check missing values
print("\nMISSING VALUES:")
print(books.isnull().sum())

# Check duplicate values
print("\nDUPLICATE ROWS:")
print(books.duplicated().sum())

# Check the genre
print("\nGENRE VALUES:")
print(books["Genre"].unique())

# Check the authors
print("\nNUMBER OF UNIQUE AUTHORS:")
print(books["Author"].nunique())

# Check the most frequent authors
print("\nTOP 10 AUTHORS:")
print(books["Author"].value_counts().head(10))

# Check the common genre
print("\nBOOKS BY GENRE:")
print(books["Genre"].value_counts())

# Check average by genre
print("\nAVERAGE RATING BY GENRE:")
print(books.groupby("Genre")["User Rating"].mean())

# Check average price by genre
print("\nAVERAGE PRICE BY GENRE:")
print(books.groupby("Genre")["Price"].mean())

# Check the most expensive books
print("\nTOP 5 MOST EXPENSIVE BOOKS:")
print(books.sort_values(by="Price", ascending=False)[["Name", "Author", "Price"]].head(5))

# Check the cheapest books
print("\nTOP 5 CHEAPEST BOOKS:")
print(books.sort_values(by="Price", ascending=True)[["Name", "Author", "Price"]].head(5))