# Day 02 – Pandas read_csv() and CSV Handling

## 1. Objective

To learn different ways of reading CSV files using Pandas and understand the parameters of the read_csv() function.set2. Library Used

- Pandas
- Requests
- StringIO (Python standard library)

## 3. Concepts Learned

### 1. Reading Local CSV

`pd.read_csv()`

Used to read a CSV file stored on the computer.

### 2. Reading CSV from URL

`pd.read_csv(url)`

Used to read CSV data directly from an online URL.

### 3. Reading URL using Requests

- requests.get()
- StringIO()

Used to retrieve online CSV content and pass it to Pandas.

### 4. Reading TSV Files

`sep='\t'`

Used when values are separated by tabs instead of commas.

### 5. Changing Index

`index_col`

Used to make a particular column the DataFrame index.

### 6. Header

`header=0`

Uses the first row as column names.

`header=None`

Indicates that the file has no header row.

### 7. Selecting Columns

`usecols`

Used to read only the required columns.

### 8. Converting DataFrame into Series

`squeeze('columns')`

Converts a single-column DataFrame into a Series.

### 9. Skipping Rows

`skiprows`

Used to skip unwanted rows while reading data.

### 10. Reading Limited Rows

`nrows`

Used to read a specific number of rows.

### 11. Encoding

`encoding='latin1'`

Helps read files containing different character encodings.

### 12. Data Types

`dtype`

Used to specify the data type of particular columns.

### 13. Date Conversion

`parse_dates`

Used to convert date columns into datetime format.

### 14. Custom Converters

`converters`

Used to apply custom functions to particular columns during reading.

### 15. Missing Values

`na_values`

Used to identify specified values as missing (NaN).

### 16. Large Datasets

`chunksize`

Used to read large datasets in smaller parts instead of loading everything at once.

## 4. What I Learned

I learned how to import CSV files from local storage and online sources.

I also learned how to customize CSV reading using different parameters such as usecols, header, index_col, dtype, parse_dates and chunksize.

## 5. Important Takeaways

- Pandas can read different CSV formats.
- We can select only the columns we need.
- We can control data types while importing.
- We can handle missing values during loading.
- Large datasets can be processed in chunks.

## 6. Future Learning

- Data Cleaning
- Handling Missing Values
- DataFrame Operations
- Exploratory Data Analysis (EDA)
