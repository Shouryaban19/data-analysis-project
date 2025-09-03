import pandas as pd
import plotly.express as px

df=pd.read_csv('dataset/iris.csv')
print(df)
print(df.columns)

plot=px.scatter(
    data_frame=df,
    x='sepal_length',
    color='species',
    y='petal_length',
    title='plot of sepal_length and petal_length'
)
plot.show()