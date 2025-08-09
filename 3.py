#Criação da lista
fruta = ['maça', 'banana', 'laranja', 'Pitaya']

print(f'Todas as frutas: {fruta[0]}')

print('------------')

#Len serve para contar o tamanho da lista
tamanho = len(fruta)
print(f'O tamanho da fruta é: {tamanho}')

print('-----------')
fruta[1] = 'uva'

#Modificação da Lista
print('Lista modificada', fruta)
print('------------')

"""
Ctrl k, comenta tudo
Ctrl U, tira o comentário de tudo
"""
#Acrescentando itens
fruta.append('morango')

#Inserindo itens
fruta.insert(1, 'abacaxi')

fruta.insert(0,'melancia')

print('Lista atualizada', fruta)
print('------------')

#Removento itens pelo índice
fruta.pop(0)
print('Lista alterada', fruta)
print('------------')

"""
#Removendo itens pelo nome
fruta.remove(f'banana')
print('Lista alterada', fruta)
print('------------')

"""

lista1 = ['chinelo', 'blusa', 'short']
lista2 = lista1.copy()

print(f'Todas as roupas: {lista1}')
print('------------')
print(f'Todas as frutas: {lista2}')
print('------------')
#Inserir na Lista 2
lista2.append('tangerina')
print('Lista alterava: ', lista2)