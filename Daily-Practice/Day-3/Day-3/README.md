# Day 3 – Web Scraping

## 1. Topics Covered

- Requests library
- BeautifulSoup
- LXML parser
- HTML parsing
- Web scraping
- Extracting data using `find()` and `find_all()`
- User-Agent headers
- For loops
- Exception handling (`try-except`)
- Handling missing values using `np.nan`
- Creating Pandas DataFrames

## 2. Libraries Used

| Library | Purpose |
|---|---|
| Requests | Fetch webpage HTML |
| BeautifulSoup | Extract information from HTML |
| LXML | Parse HTML |
| NumPy | Handle missing values |
| Pandas | Create DataFrames |

## 3. Practice Task

Scraped company information from AmbitionBox.

Extracted:
- Company name
- Rating
- Reviews
- Company type
- Headquarters
- Company age
- Number of employees

## 4. What I Learned

I learned how to fetch HTML from a website, parse it using BeautifulSoup, extract specific information and convert that information into a Pandas DataFrame.

## 5. Next Improvement

Combine the data from all 10 pages into one DataFrame and export it as a CSV file.