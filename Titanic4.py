# Activity 1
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

# Activity 2
df = pd.read_csv('Iris Dataset.csv')

df.head(5)

df.isnull().sum()

df.describe()

labels = ['Id', 'SepalLengthCm', 'SepalWidthCm', 'PetalLengthCm', 'PetalWidthCm']

for label in labels:
    print('Distribution of', label)

    sns.boxplot(x=df[label])
    plt.show()

numeric_data2 = df.select_dtypes(include=['number'])
plt.figure(figsize = (8,6))
sns.heatmap(numeric_data2.corr(), annot=True, cmap='coolwarm')
plt.title('Correlation Heatmap')
plt.show()

labels2 = ['Id', 'SepalLengthCm', 'SepalWidthCm', 'PetalLengthCm', 'PetalWidthCm']
for label2 in labels2:
    print('Distribution of', label2)
    sns.histplot(data[label2], kde=True)
    plt.show()

labels3 = ['Id', 'SepalLengthCm', 'SepalWidthCm', 'PetalLengthCm', 'PetalWidthCm']
for label3 in labels3:
    print('Skewness of', label3)
    print(data[label3].skew())
    