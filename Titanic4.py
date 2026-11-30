import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv('Titanic Dataset.csv')

data.head(5)

sns.countplot(data=data, x='Gender', hue='Survived')
plt.title('Passengers survived by Gender')
plt.show()

sns.countplot(data=data, x='Pclass', hue='Survived')
plt.title('Survival by Passenger Class')
plt.show()

sns.histplot(data['Age'], bins=40, kde=False)
plt.title('Distribution of Passenger Age')
plt.xlabel('Age')
plt.ylabel('Number of Passengers')
plt.show()

sns.countplot(data=data, x='Gender')
plt.title('Passengers by Gender')
plt.show()

sns.countplot(data=data, x='Survived', hue='SibSp', palette='mako')
plt.title('Survival by Number of Siblings/Spouses')
plt.show()

sns.countplot(data=data, x='Survived', hue='Parch', palette='mako')
plt.title('Survival by Number of Parents/Children')
plt.show()

sns.histplot(data['Fare'], kde=True)
plt.title('Distribution of Fare')
plt.xlabel('Fare')
plt.ylabel('Frequency')
plt.show()

sns.boxplot(data=data, x='Pclass', y='Age', hue='Pclass', palette='winter', legend=False)
plt.title('Age Distribution of Passenger Class')
plt.show()

numeric_data = data.select_dtypes(include = ['number'])
plt.figure(figsize=(10,7))
sns.heatmap(numeric_data.corr(), annot=True, cmap='coolwarm')
plt.title('Correlation Heatmap')
plt.show()