import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv('IMDB Dataset(1).csv')

data.head(5)

data.isnull().sum()

plt.hist(data['Runtime'])
plt.ylabel("Count of movies")
plt.xlabel("Runtime")

plt.hist(data['IMDB_Rating'])
plt.ylabel('Count of movies')
plt.xlabel('IMDB Rating')

data['IMDB_Rating'].unique()

bins_rating = np.arange(8, 10,0.20)
plt.hist(data['IMDB_Rating'], edgecolor='black', bins=bins_rating, color='g')
plt.ylabel('Count of movies')
plt.xlabel('IMDB Rating')
plt.xticks(bins_rating)