import pandas as pd

produtos = ['Notebooks', 'Smartphone', 'Tablet', 'Smartwatch', 'Câmera', 'Notebook']
lista_estoque = [16, 26, 19, 13, 25, 9]

# print(produtos)
# print(lista_estoque)

serie_pandas = pd.Series(lista_estoque)
print(serie_pandas)
print(serie_pandas[0])
print(serie_pandas[[1, 3]])
print(serie_pandas + 20)
print(serie_pandas[serie_pandas > 15])

print('\nSéries com Índices Personalizados')
estoque = pd.Series(lista_estoque, index=produtos)

print('\nSérie Estoque de Produtos')
print(estoque)

print('\nQuanidade de Notebooks')
print(estoque['Notebooks'])


print('\nMútiplos Valores')
print(estoque[['Notebooks', 'Câmera']].values)
print(estoque[['Notebooks', 'Câmera']])

print('\nSuporte à Valores Nulos')
estoque['Headphone'] = None
print(estoque)


print('\nSuporte na Operação Matemática c/ Valores Nulos')
print('Aumentando os valores em 5')
print(estoque + 5)

lista_precos = [3500, 2500, 1200, 900, 1500, 2600]
precos = pd.Series(lista_precos, index=produtos)
print('\nPreços')
print(precos)

print('\nValor Total do estoque por produto: ')
print(precos * estoque)


print('\nMostrando valores acima de 20:')
print(estoque[estoque > 20])