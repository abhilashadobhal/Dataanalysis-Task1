1. What are missing values and how do you handle them?

Missing values are blanks/null entries in data.

Handle by removing rows/columns (dropna) or imputing values (mean/median/mode).

2. How do you treat duplicate records?

Detect with duplicated() and remove using drop_duplicates().

Sometimes standardize text/case before removal.

3. Difference between dropna() and fillna() in Pandas?

dropna(): Removes rows/columns with null values.

fillna(): Replaces null values with a given value (mean, median, etc.).

4. What is outlier treatment and why is it important?

Outliers are extreme values that differ from most data.

Treat by capping, removing, or transforming. Important because they distort analysis and models.

5. Explain the process of standardizing data.

Making data consistent (e.g., lowercase text, uniform categories, scaling numbers, consistent units).

6. How do you handle inconsistent data formats (e.g., date/time)?

Convert all to a common format using parsing (e.g., pd.to_datetime() in Pandas).

7. What are common data cleaning challenges?

Missing data, duplicates, inconsistent formats, mixed data types, outliers, noisy/unstructured text.

8. How can you check data quality?

Use summary stats (df.info(), df.describe()), check nulls/duplicates, validate ranges, and consistency checks.