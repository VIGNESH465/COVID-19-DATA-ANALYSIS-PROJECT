import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("COV_DATA.csv")
print(df.head())

df['cumulative_confirmed'] = df['confirmed'].cumsum()
df['cumulative_recovered'] = df['recovered'].cumsum()
df['cumulative_deaths'] = df['deaths'].cumsum()

import matplotlib.pyplot as plt

plt.figure(figsize=(10,5))
plt.plot(df['date'], df['cumulative_confirmed'], label='Confirmed')
plt.plot(df['date'], df['cumulative_recovered'], label='Recovered')
plt.plot(df['date'], df['cumulative_deaths'], label='Deaths')
plt.xticks(rotation=45)
plt.legend()
plt.title("COVID-19 Cumulative Trend")
plt.show()

import seaborn as sns

sns.heatmap(df[['confirmed','recovered','deaths']].corr(), annot=True)
plt.title("Correlation Heatmap")
plt.show()
