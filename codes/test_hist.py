import pandas as pd
import plotly.express as px

df=pd.read_csv('dataset/iris.csv')
df1=df.groupby(['species']).mean()
print(df1)

plot=px.histogram(
    data_frame=df,
    x='sepal_length',
    nbins=15,
    color='species',

    barmode='group',
    title='Distribution of sepal_length'
)
plot.show()