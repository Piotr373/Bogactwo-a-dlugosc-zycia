import  pandas as pd 
import matplotlib.pyplot as plt 
from matplotlib.ticker import FuncFormatter
import plotly.express as px
import seaborn as sns


gapminder  = px.data.gapminder()




gap82_07 =  gapminder[(gapminder["year"].isin([1982,2007])) & (gapminder["continent"].isin(["Asia","Europe"]))]




ax = sns.FacetGrid(data=gap82_07, col="year", hue="continent")


ax.map(sns.scatterplot, "gdpPercap", "lifeExp")

ax.add_legend(title = "Kontynent")
ax.set(ylim=(0,90),yticks=[0,30,60,90], xticks=[0,25000,50000])




plt.tight_layout()
plt.show()


