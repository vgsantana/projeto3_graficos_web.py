import plotly.express as px
import pandas as pd

df = pd.read_csv(r'data\ecommerce_estatistica.csv')
print(df.head().to_string())

# Analise e informacoes do df
print(df.info())
print(df.describe())
