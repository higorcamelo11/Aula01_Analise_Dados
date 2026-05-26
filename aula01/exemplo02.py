import pandas as pd

df_vendas = pd.read_excel('vendas_eletronicos.xlsx')
print(df_vendas.head())

#prin(df_vendas['Faturamento Total (R$)'])
print(f'\nFaturamento total: {df_vendas['Faturamento Total (R$)'].sum()}')

print(f'\nMaior valor de Faturamento: R$ {df_vendas['Faturamento Total (R$)'].max()}')
valor = df_vendas['Faturamento Total (R$)'].max()
print(df_vendas[df_vendas['Faturamento Total (R$)'] == valor][['Produto', 'Faturamento Total (R$)']])

print(f'\nMenor valor de Faturamento: R$ {df_vendas['Faturamento Total (R$)'].min()}')

print(f'\nMédia dos Preços Praticados: R$ {df_vendas['Preço por Unidade (R$)'].mean()}')

media_vendidos = df_vendas['Unidades Vendidas'].mean()
print(f'\nMédia vendidos: {media_vendidos}')

print('\nProdutos com vendas acima da média: R$ ')
print(df_vendas[df_vendas['Unidades Vendidas'] < media_vendidos])


