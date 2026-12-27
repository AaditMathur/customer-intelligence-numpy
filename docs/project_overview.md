# Project Overview — NumPy Customer Intelligence System

## 1. Objective

The objective of this project is to apply NumPy concepts to a practical customer analytics problem.

A synthetic dataset containing 100 customer records is generated and analyzed using numerical and statistical operations.

## 2. Dataset Structure

The dataset contains five features:

| Feature | Description |
|---|---|
| Age | Customer's age |
| Income | Customer's income (in thousands) |
| Spending Score | Customer spending score (1–100) |
| Purchases | Number of purchases |
| Order Value | Order value |

## 3. Implementations

### Implementation 1 — Dataset Generation
Generated a synthetic dataset using NumPy random functions and combined individual feature arrays into a two-dimensional array.

### Implementation 2 — Dataset Inspection
Examined the dataset using array attributes and operations such as shape, dimensions, size, indexing, and slicing.

### Implementation 3 — Customer Segmentation
Used Boolean masks to classify customers into low, medium, and high spending categories.

### Implementation 4 — Statistical Analysis
Calculated mean, median, standard deviation, coefficient of variation, and percentiles.

### Implementation 5 — Feature Relationships
Used Pearson correlation to examine the relationship between customer income and spending score.

### Implementation 6 — Feature Scaling
Implemented:
- Min-Max normalization
- Z-score standardization

### Implementation 7 — Customer Ranking
Calculated estimated spending and ranked customers using `np.argsort()` and advanced indexing.

### Implementation 8 — Interactive Analysis System
Integrated the implementations into a menu-driven Python program that allows users to select different analysis operations.

## 4. NumPy Concepts Applied

- Array creation and manipulation
- Indexing and slicing
- Boolean indexing
- Vectorization
- Broadcasting
- Statistical aggregation
- Correlation
- Feature scaling
- Sorting and advanced indexing
- Random data generation

## 5. Learning Outcomes

Through this project, I practiced applying NumPy to a structured data analysis task and developed an understanding of how numerical arrays can be used to analyze customer information.

## 6. Future Scope

- Data visualization using Matplotlib and Seaborn
- Analysis using real-world datasets
- More advanced customer segmentation
- Integration with Pandas and Scikit-learn
