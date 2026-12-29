
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Loading datasets
tips = sns.load_dataset('tips')
titanic = pd.read_csv('tested.csv')
flights = sns.load_dataset('flights')
iris = sns.load_dataset('iris')

print(titanic.head())

# 1. Scatterplot (Numerical vs Numerical)
# sns.scatterplot(data=tips, x='total_bill', y='tip',
#                 hue='sex', style='smoker', size='size')
# plt.show()

# 2. Barplot (Categorical vs Numerical)
# sns.barplot(data=titanic, x='Pclass', y='Age', hue='Embarked')
# plt.show()

# 3. Boxplot (Categorical vs Numerical)
# sns.boxplot(data=titanic, x='Embarked', y='Age', hue='Survived')
# plt.show()

# 4. Distribution Plot
# sns.histplot(data=titanic, x='Age', hue='Survived', kde=True)
# plt.show()

# 5. Heatmap (Categorical vs Categorical)
# sns.heatmap(pd.crosstab(titanic['Pclass'], titanic['Survived']))
# plt.show()

# 6. Survival Percentage
# (titanic.groupby('Pclass')['Survived'].mean() * 100).plot(kind='bar')
# plt.show()

# 7. Clustermap
# sns.clustermap(pd.crosstab(titanic['SibSp'], titanic['Survived']))
# plt.show()

# 8. Pairplot
# sns.pairplot(iris, hue='species')
# plt.show()

# 9. Lineplot
# new = flights.groupby('year')['passengers'].sum().reset_index()
# sns.lineplot(data=new, x='year', y='passengers')
# plt.show()

# 10. Pivot Table Heatmap
sns.heatmap(
    flights.pivot_table(
        index='month',
        columns='year',
        values='passengers'
    )
)
plt.show()
