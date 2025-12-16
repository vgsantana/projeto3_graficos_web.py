import plotly.express as px
import pandas as pd

# Graficos para visualizacao

# Histograma
def cria_histograma(df): 
    fig = px.histogram(
        df,
        x='Preço',
        nbins=30,
        title='Distribuicão de Preços'
    )
    return fig

''' 
O Gráfico de Histograma nos permite perceber a precificacão dos produtos e onde ela está mais concentrada, podendo extrair daí o público alvo (segmentacão).
'''


# Grafico de densidade
def cria_grafico_densidade(df): 
    generos_validos = df['Gênero'].value_counts()
    generos_validos = generos_validos[generos_validos > 10].index

    df_filtrado = df[df['Gênero'].isin(generos_validos)]

    fig = px.histogram(
        df_filtrado,
        x='Preço',
        color='Gênero',
        histnorm='probability density',
        barmode='overlay',
        opacity=0.6,
        title='Distribuição de Preços por Gênero'
    )
    return fig

''' 
O Gráfico de Densidade nos mostra a variedade de precos por categoria, Algumas categorias foram excluídas por baixa representatividade estatística.
'''

# Barra
def cria_grafico_barra(df):

    df_bar = (
        df.groupby('Gênero')['Qtd_Vendidos_Cod']
        .mean()
        .reset_index()
    )

    df_bar = df_bar.sort_values('Qtd_Vendidos_Cod', ascending=False)

    fig = px.bar(
        df_bar,
        x='Gênero',
        y='Qtd_Vendidos_Cod',
        title='Quantidade Média de Vendas por Gênero'
    )
    return fig

''' 
O Gráfico de Barra nos mostra a média de vendas por categoria.
'''

# Dispersao
def cria_grafico_dispersao(df): 
    fig = px.scatter(
        df,
        x='Preço',
        y='Desconto',
        title='Preço x Desconto',
        opacity=0.6
    )
    return fig

''' 
O Gráfico de Dispersão aponta para descontos dados, o valor daos descontos por valor de produto, também importante para saber se tem impacto nas vendas.
'''

# Pizza
def cria_grafico_pizza(df): 
    df['Avaliacoes'] = pd.cut(
        df['Nota'],
        bins=[0,2,3,4,5.1],
        labels=['Ruim (1-2)', 'Regular (3)', 'Bom (4)', 'Excelente (5)']
    )

    avaliacoes_por_faixa = df['Avaliacoes'].value_counts().sort_index().reset_index()

    avaliacoes_por_faixa.columns = ['Faixa', 'Quantidade']

    fig = px.pie(
        avaliacoes_por_faixa,
        names='Faixa',
        values='Quantidade',
        title='Distribuicão das Avaliacões dos Produtos',
        hole=0.4 # deixa mais moderno (opcional)
    )

    fig.update_traces(
        textposition = 'inside',
        textinfo='percent+label'
    )
    return fig

''' 
O Gráfico de Pizza mostra a avaliacão dos produtos, para extrair a qualidade percebida pelos clientes, importante para saber se o produto
é capaz de fazer o cliente se fidelizar e recomendar para outras pessoas, o que impacta nas vendas.
'''

# Regressao
def cria_grafico_regressao(df): 
    fig = px.scatter(
        df,
        x='Nota',
        y='Qtd_Vendidos_Cod',
        trendline='ols',
        title='Vendas por Nota'
    )
    return fig

''' 
O Gráfico de Regressão análisa a qualidade do produto percebida pelo cliente e o impacto nas vendas.
'''

# Mapa de calor
def cria_mapa_calor(df): 
    df_corr =  df[['Qtd_Vendidos_Cod', 'Preço_MinMax', 'Desconto_MinMax', 'Nota_MinMax']].corr()
    
    fig = px.imshow(
        df_corr,
        text_auto=True,
        title='Mapa de Correlacão'
    )
    return fig

''' 
O Gráfico de calor nos mostra a correlacao entre as variáveis analisadas com o numero de vendas.
'''