import  pandas as pd 
import matplotlib.pyplot as plt 
import plotly.express as px
import seaborn as sns


gapminder  = px.data.gapminder()

gap07 =  gapminder[(gapminder["year"] == 2007 ) & (gapminder["continent"].isin(["Asia","Europe"]))]
plt.figure(figsize=(8, 5))

ax = sns.scatterplot(data=gap07, x = "gdpPercap" , y = "lifeExp" , hue="continent")


ax.set(xlabel="PKB per capita [USD]", ylabel="Oczekiwana dlugosc zycia [lata]",)


ax.legend(title = "Kontynent")

plt.tight_layout()
plt.show()




