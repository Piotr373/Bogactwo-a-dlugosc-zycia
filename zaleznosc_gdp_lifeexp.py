import  pandas as pd 
import matplotlib.pyplot as plt 
from matplotlib.ticker import FuncFormatter
import plotly.express as px
import seaborn as sns


gapminder  = px.data.gapminder()

gap07 =  gapminder[(gapminder["year"] == 2007 ) & (gapminder["continent"].isin(["Asia","Europe"]))]
plt.figure(figsize=(8, 5))

ax = sns.scatterplot(data=gap07, x = "gdpPercap" , y = "lifeExp" , hue="continent")


ax.set(xlabel="PKB per capita [USD]", ylabel="Oczekiwana dlugosc zycia [lata]",)

ax.legend(title = "Kontynent")
ax.set_ylim(0,90)
ax.set_yticks([0,30,60,90])
ax.set_xticks([0,25000,50000])
ax.xaxis.set_major_formatter(FuncFormatter(lambda x , pos: f"{int(x/1000)}" " tys."))
plt.tight_layout()
plt.show()




