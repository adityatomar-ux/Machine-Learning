import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("placement_cgpa_iq_dataset.csv  ")
a =df.head()
print(a)

b = df.info()
print(b)
#df=df.iloc[:,1:]
#print(df)
#c=df.shape
#print(c)
d=plt.scatter(df["cgpa"],df['iq'],c=df['placement'])
plt.show()
#c=df['placement'] means assign colors according to the values in the placement column.
x = df.iloc[:,0:2]#independent
y=df.iloc[:,-1]# thisis for the last colum and all rows you want dependent
print(x)
print(y)
from sklearn.model_selection import train_test_split
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.1)
print(x_train)

from sklearn.preprocessing import StandardScaler  # scaling is only for the inf ormaiton not answer

scaler = StandardScaler()

x_train = scaler.fit_transform(x_train)

print(x_train)
x_test = scaler.transform(x_test)
print(x_test)
from sklearn.linear_model import LogisticRegression
clf= LogisticRegression()
#model training
clf.fit(x_train,y_train)
v = clf.predict(x_test)
print(v)
print(y_test)
from sklearn.metrics import accuracy_score#this is for the accuracy score
acc=accuracy_score(y_test,v)
print(acc)
from mlxtend.plotting import plot_decision_regions#what apttern it notice

plot_decision_regions(
    x_train,
    y_train.values,
    clf=clf,
    legend=2
)
plt.show()
import pickle
model=pickle.dump(clf,open('model.pkl','wb'))