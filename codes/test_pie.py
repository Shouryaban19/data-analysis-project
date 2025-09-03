import pandas as pd
import plotly.express as px

df=pd.read_csv('dataset/tips.csv')
print(df.columns)

plot=px.pie(
    data_frame=df,
    values='tip',
    names='day',
    hole=0.5,
    title='Tips for Male and Female'
)
plot.show()