import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

data = pd.read_csv('Weather Dataset.csv')

data.head(5)

data.info()

data.isnull().sum()

mean_temp = np.mean(data['Temperature (C)'])
print("Mean Temperature is:", mean_temp)

var_temp = np.var(data['Temperature (C)'])
print("Variation of Temperature is:", var_temp)

standard_deviation = np.std(data['Temperature (C)'])
print("Standard Deviation of Temperature is:", standard_deviation)

for i in range(1, 13):
    month = data.loc[data['month'] == 1]['Temperature (C)']
    print("For month" + str(1))
    print("Mean temperature is " + str(np.mean(month)))
    print("Standard deviation is" + str(np.std(month)) + "\n")




