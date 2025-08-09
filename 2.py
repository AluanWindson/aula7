fruta = []

for i in range(3):
    x = input(f"Digite o nome da {i+1}ª fruta: ")
    fruta.append(x)
print(f'Lista de frutas{fruta}')   
#fruta = input(f'Digite o nome da {i+1} fruta: ')
print(f"Primeira fruta: ", {fruta [0]} )
print(f"Ultima fruta: ", {fruta [-1]} )
