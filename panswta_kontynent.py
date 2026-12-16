import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import plotly.express as px
gapminder = px.data.gapminder()

gap07 = gapminder[gapminder["year"] == 2007]

kolejnosc  = gap07["continent"].value_counts().index 
plt.figure(figsize=(8,5))
ax = sns.countplot(data=gap07 , y = "continent" , order=kolejnosc)


ax.set_title("Liczba państw w kontynentach(2007)", loc="left")
ax.set_xlabel("Liczba państw")
ax.set_ylabel("")

plt.tight_layout()
plt.show()