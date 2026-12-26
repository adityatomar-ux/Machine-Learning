import pandas as pd
#opening a local csv file
df = pd.read_csv('placement_cgpa_iq_dataset.csv')
print(df)
#i]opening from url
import requests
from io import StringIO
url=''
headers ={"User-Agent":"Mozilla/5.0(Macintosh;Intel Mac OS X 10.14;rv:66.0)Gecko/20100101 Firefox/66.0"}
req=requests.get(url,headers=headers)
data=StringIO(req.text)
pd.read_csv(data)
#for tab seerated value
df = pd.read_csv('movie_titles_metadata.tsv',sep='\t')
# to remove index
pd.read_csv("",index_col='name of colun you wan tto make index')
#1 for taking first row as a colm name and 0 for not taking
pd.read_csv('',header=0)#or1
#colm u need from csv data
pd.read_csv('',usecols=['','',''])
#i want one colm only and in 1 d 
df = pd.read_csv(
    'data.csv',
    usecols=['CGPA']
).squeeze('columns')
#skip row
pd.read_csv("",skiprows=[0,1])
#nrow rows u want
pd.read_csv('',nrows=100)
#Different languages have different characters. Encoding helps Python read them correctly.
df = pd.read_csv("data.csv", encoding="latin1")
'''It controls whether Pandas should stop reading a CSV when it finds a bad row.
df = pd.read_csv("data.csv", error_bad_lines=False)
Meaning:
- False → Skip problematic rows instead of stopping with an error.
- True → Stop and show an error when a problematic row is found.'''
#to change the data type o fany colm
pd.read_csv('',dtype={'target':int})
#colm which is date but showing string
pd.read_csv('',parse_dates=['date'])
# You want to convert long team names into short names.
def rename(name):
    if name == "Royal Challengers Bangalore":
        return "RCB"
    else:
        return name
df = pd.read_csv(
    "IPL Matches 2008-2020.csv",
    converters={'team1': rename}
)    
#na_values = diff name or value but you ean atto detect it as nan
pd.read_csv('',na_values=[''])
#loading huge data set in chunks
df =pd.read_csv('',chunksize=5000)
for chunks in df:
    print(chunks.shape)
#Taking CSV data from a URL
import pandas as pd

url = "https://example.com/data.csv"

df = pd.read_csv(url)

print(df.head())


