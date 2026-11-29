# Amazon-Books-Analysis
Data analysis of Amazon bestselling books using Python, Pandas, and Matplotlib.

## 1. Project overview 
This project explores Amazon's Top 50 Bestselling Books dataset from 2009 to 2019 using Python.

The main objective is to analyze bestselling books, identify patterns in book genres, authors, prices, and user ratings, and communicate the findings through data visualizations.

Through this project, I applied data analysis techniques to explore the dataset and gain insights into the characteristics of Amazon bestselling books

## 2. Dataset description

The dataset used in this project is the Amazon Top 50 Bestselling Books dataset, covering the years 2009 to 2019.

It contains 550 records and 7 columns, including:

| Column | Description |
|---|---|
| Name | Book title |
| Author | Book author |
| User Rating | Average user rating |
| Reviews | Number of user reviews |
| Price | Book price |
| Year | Year the book appeared in the dataset |
| Genre | Book category (Fiction or Non-Fiction) |

The dataset provides information that allows us to explore bestselling books, compare genres, analyze book prices, and investigate user ratings over time.

## 3. Tools and technologies

The following tools and libraries were used in this project:

- Python: Programming language used to perform data analysis.
- Pandas: Used for data loading, cleaning, manipulation, and exploration.
- Numpy: Used for numerical operations.
- Matplotlib: Used to create data visualizations.

## 4. Project objectives

The main objectives of this project are:

- Analyze the distribution of Fiction and Non-Fiction books.
- Identify the authors with the highest number of appearances in the dataset.
- Explore the distribution of book prices.
- Compare average book prices and user ratings across genres.
- Investigate the relationship between book prices and user ratings.
- Analyze changes in average user ratings between 2009 and 2019.
- Develop meaningful insights through data exploration and visualization.

## 5. Data visualizations

The following visualizations were created using Matplotlib to explore the Amazon Bestselling Books dataset.

### a. Number of Bestselling Books by Genre

![Books by Genre](visualizations/books_by_genre.png)

### b. Average User Rating by Genre

![Average Rating by Genre](visualizations/average_rating_by_genre.png)

### c. Top 10 Authors with the Most Bestselling Books

![Top 10 Authors](visualizations/top_10_authors.png)

### d. Average Book Price by Genre

![Average Price by Genre](visualizations/average_price_by_genre.png)

### e. Distribution of Book Prices

![Book Price Distribution](visualizations/book_price_distribution.png)

### f. Relationship Between Book Price and User Rating

![Price vs Rating](visualizations/price_vs_rating.png)

### g. Average User Rating Over Time

![Average Rating Over Time](visualizations/average_rating_over_time.png)

## 6. Results

The analysis of Amazon's Top 50 Bestselling Books dataset revealed the following findings:

- Genre Distribution: Non-Fiction books appeared more frequently in the dataset, with 310 records compared to 240 Fiction records.

- Average Ratings: Fiction books had a slightly higher average rating (4.65) than Non-Fiction books (4.60). However, the ratings were very similar.

- Book Prices: Non-Fiction books had a higher average price ($14.84) than Fiction books ($10.85).

- Top Authors: Jeff Kinney was the most frequently appearing author, with 12 appearances.

- Price Distribution: Most books were concentrated in the lower price ranges, while relatively few books had very high prices.

- Price and Ratings: The scatter plot suggested a possible positive relationship between book prices and user ratings. Further statistical analysis would be needed to determine the strength of this relationship.

- Ratings Over Time: Average user ratings decreased in 2012 but increased consistently every year from 2013 through 2019.
