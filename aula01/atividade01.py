import pandas as pd

livros_disponiveis = ['Literatura Brasileira', 'Literatura Estrangeira', 'Ciências', 'Matemática', 'História']
quantidade_disponiveis = [12, 9, 18, 14, 20]
livro_emprestado = [4, 2, 7, 5, 6]

livros = pd.Series(quantidade_disponiveis, index=livros_disponiveis)
emprestado = pd.Series(livro_emprestado, index=livros_disponiveis)
total = livros - emprestado

total['Filosofia'] = None

print('\nLivros para empréstimo: ')
print(total)

print('\nAinda possuem mais de 10')
print(total[total > 10])
