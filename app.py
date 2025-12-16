from dash import Dash, dcc, html
import pandas as pd

from graficos import cria_histograma
from graficos import cria_grafico_densidade
from graficos import cria_grafico_dispersao
from graficos import cria_grafico_barra
from graficos import cria_grafico_pizza
from graficos import cria_grafico_regressao
from graficos import cria_mapa_calor

df = pd.read_csv(r'data\ecommerce_estatistica.csv')

app = Dash(__name__)

app.layout = html.Div([
    html.H1('Análise de Vendas - E-comerce'),

    dcc.Graph(figure=cria_histograma(df)),
    dcc.Graph(figure=cria_grafico_densidade(df)),
    dcc.Graph(figure=cria_grafico_barra(df)),
    dcc.Graph(figure=cria_grafico_dispersao(df)),
    dcc.Graph(figure=cria_grafico_pizza(df)),
    dcc.Graph(figure=cria_grafico_regressao(df)),
    dcc.Graph(figure=cria_mapa_calor(df))

])

if __name__ == '__main__':
    app.run(debug=True)