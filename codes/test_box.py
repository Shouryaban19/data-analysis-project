import pandas as pd
import plotly.express as px

df=pd.read_csv('dataset/iris.csv')
df1=df.groupby(['species']).mean()
print(df)
'''
plot=px.box(
    data_frame=df,
    x='species',
    y='petal_width',
    title='Box plot showing average sepal_width across species'
)
'''
plot=px.violin(
    data_frame=df,
    x='species',
    y='sepal_width',
    color='species',
    title='Violin plot showing average sepal_width across species'
)
plot.show()