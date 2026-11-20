import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import statistics as stats

data = pd.read_csv('Titanic Dataset.csv')
data.head(5)

data.dtypes

data.isnull().sum()

mean_age = np.mean(data['Age'])
print("Mean Age of Passengers is -", mean_age)

mean_fare = np.mean(data['Fare'])
print("Mean Fare of Passengers is -", mean_fare)

median_age = np.median(data['Age'])
print("Median value of Age is -", median_age)

median_fare = np.median(data['Fare'])
print("Median value of Fare is -", median_fare)

mode_class = stats.mode(data['Pclass'])
print("Mode value of PClass - ", mode_class)

mode_gender = data['Gender'].value_counts().index[0]
print("Mode of Feature gender -",mode_gender)