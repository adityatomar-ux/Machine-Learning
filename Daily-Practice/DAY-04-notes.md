# Day 04 – Seaborn Data Visualization Notes

## 1. What is Seaborn?

Seaborn is a Python visualization library built on top of Matplotlib.

It is used to create attractive and informative statistical graphs.

```python
import seaborn as sns
import matplotlib.pyplot as plt
```

## 2. Types of Data Visualization

### A. Scatterplot (Numerical vs Numerical)

- Used to show the relationship between two numerical variables.
- Helps identify patterns, trends and outliers.

```python
sns.scatterplot(data=tips, x='total_bill', y='tip')
plt.show()
```

Important parameters:
- `hue`: Different colors based on categories.
- `style`: Different marker styles.
- `size`: Changes marker size.

### B. Barplot (Categorical vs Numerical)

- Used to compare numerical values across categories.
- By default, Seaborn displays the mean of the numerical variable for each category.

```python
sns.barplot(data=titanic, x='Pclass', y='Age')
plt.show()
```

Example: Comparing average passenger age across passenger classes.

### C. Boxplot (Categorical vs Numerical)

- Used to understand the distribution of numerical data across categories.
- Helps identify outliers.
- Shows median, quartiles and whiskers.

```python
sns.boxplot(data=titanic, x='Embarked', y='Age')
plt.show()
```

Important:
- Middle line = Median
- Box = Interquartile Range (IQR)
- Dots outside whiskers = Potential outliers

### D. Distribution Plot

- Used to understand the distribution of numerical data.
- Helps identify whether data is normally distributed or skewed.

```python
sns.histplot(data=titanic, x='Age', kde=True)
plt.show()
```

Important:
- `kde=True` adds a smooth density curve.
- Histogram shows frequency distribution.

Note: `sns.distplot()` is deprecated. Use `histplot()` or `displot()` instead.

### E. Heatmap (Categorical vs Categorical)

- Used to visualize values in a matrix using different colors.
- Can show relationships between categorical variables using a crosstab.

```python
sns.heatmap(pd.crosstab(titanic['Pclass'], titanic['Survived']))
plt.show()
```

`pd.crosstab()` creates a frequency table.

### F. Groupby and Survival Percentage

Used to calculate the survival percentage for each passenger class.

```python
(titanic.groupby('Pclass')['Survived'].mean() * 100).plot(kind='bar')
plt.show()
```

Why mean?

Because Survived contains binary values:
- 0 = Not survived
- 1 = Survived

The mean of these values gives the survival proportion.

Multiplying by 100 converts it into a percentage.

### G. Clustermap

- Used to visualize data along with hierarchical clustering.
- Groups similar rows and columns together.

```python
sns.clustermap(pd.crosstab(titanic['SibSp'], titanic['Survived']))
plt.show()
```

### H. Pairplot

- Used to visualize pairwise relationships between numerical columns.
- Creates multiple scatterplots and distribution plots.
- Useful for Exploratory Data Analysis (EDA).

```python
sns.pairplot(iris, hue='species')
plt.show()
```

`hue` separates different species using colors.

### I. Lineplot (Numerical vs Numerical)

- Used to show trends and changes over time.
- Commonly used for time-series data.

```python
new = flights.groupby('year')['passengers'].sum().reset_index()

sns.lineplot(data=new, x='year', y='passengers')
plt.show()
```

### J. Pivot Table Heatmap

- Used to summarize data in rows and columns.
- Helps understand patterns between multiple variables.

```python
sns.heatmap(
    flights.pivot_table(
        index='month',
        columns='year',
        values='passengers'
    )
)
plt.show()
```

Here:
- `index`: Rows
- `columns`: Columns
- `values`: Values to summarize

## 3. Important Differences

| Plot | Main Purpose |
|---|---|
| Scatterplot | Relationship between two numerical variables |
| Barplot | Compare numerical values across categories |
| Boxplot | Distribution and outliers |
| Histogram | Frequency distribution |
| Heatmap | Matrix visualization |
| Clustermap | Hierarchical clustering |
| Pairplot | Pairwise feature relationships |
| Lineplot | Trends over time |

## 4. Important Functions to Remember

| Function | Purpose |
|---|---|
| sns.scatterplot() | Scatterplot |
| sns.barplot() | Barplot |
| sns.boxplot() | Boxplot |
| sns.histplot() | Histogram |
| sns.displot() | Distribution visualization |
| sns.heatmap() | Heatmap |
| sns.clustermap() | Clustermap |
| sns.pairplot() | Pairplot |
| sns.lineplot() | Lineplot |
| pd.crosstab() | Frequency table |
| pivot_table() | Summarize data |

## 5. Interview Questions

**Q1. What is Seaborn?**

Seaborn is a Python library used for statistical data visualization.

**Q2. Difference between barplot and countplot?**

Barplot compares a numerical value across categories. Countplot counts the number of observations in each category.

**Q3. Why do we use a boxplot?**

To understand data distribution, median, quartiles and potential outliers.

**Q4. What is the purpose of hue?**

Hue separates data into different categories using colors.

**Q5. What is a pairplot?**

It shows pairwise relationships between numerical features in a dataset.

**Q6. What is a heatmap?**

A heatmap represents numerical values using different colors in a matrix.

**Q7. Why do we use KDE?**

KDE estimates and displays the smooth probability density distribution of data.

**Q8. Why do we use pivot_table?**

To summarize and analyze data based on rows, columns and values.

## 6. Day 04 Summary

Today I learned how to visualize numerical and categorical data using Seaborn.

I practiced different plots and understood how visualization helps in Exploratory Data Analysis (EDA).

**Libraries:** Pandas, Seaborn and Matplotlib.

**Status:** Completed ✅