# NumPy Customer Intelligence System

A Python-based customer analytics project built using **NumPy**. This project generates a synthetic customer dataset and performs statistical analysis, customer segmentation, feature correlation, data scaling, and customer ranking.

## Project Overview

The objective of this project is to understand and apply NumPy concepts to a practical data analysis problem.

A synthetic dataset of 100 customers is generated, containing five features:

- Age
- Income
- Spending Score
- Number of Purchases
- Order Value

## Features

### 1. Dataset Overview
- Displays the number of customers and features.
- Shows dataset dimensions, shape, and column names.

### 2. Customer Segmentation
- Divides customers into low, medium, and high spending groups.
- Calculates the percentage of customers in each group.

### 3. Statistical Analysis
- Calculates mean and median.
- Calculates standard deviation.
- Computes coefficient of variation.
- Identifies the feature with the highest coefficient of variation.
- Calculates percentiles.

### 4. Feature Relationships
- Uses Pearson correlation to examine the relationship between income and spending score.
- Displays the correlation matrix.

### 5. Feature Scaling
- Implements Min-Max normalization.
- Implements Z-score standardization.

### 6. Customer Ranking
- Estimates customer spending using purchases multiplied by order value.
- Ranks customers in descending order of estimated spending.

## Technologies Used

- Python
- NumPy

## Concepts Practiced

- NumPy arrays and array creation
- Array indexing and slicing
- Boolean masking
- Vectorized operations
- Aggregation functions
- Statistical functions
- Correlation matrices
- Broadcasting
- Normalization and standardization
- Sorting and advanced indexing
- Python functions and loops

## Installation and Usage

1. Clone this repository.
2. Install the required dependency:

   `pip install -r requirements.txt`

3. Run the project:

   `python main.py`

## Project Status

**Completed:** Core NumPy customer analytics implementation.

**Future improvements:**
- Add data visualization using Matplotlib and Seaborn.
- Use real-world customer datasets.
- Expand customer segmentation using multiple features.
- Implement additional statistical and linear algebra operations.

---

*This project was developed as part of my journey toward learning Data Science and Machine Learning.*
