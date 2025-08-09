"""
2. Faça um programa que leia e valide as seguintes informações:

- Nome: maior que 3 caracteres;
- Idade: entre 0 e 150;
- Salário: maior que zero;
- Sexo: 'f' ou 'm';
- Estado Civil: 's', 'c', 'v', 'd';

"""
nome = input('Digite o seu nome: ')

while len(nome)<3:
    print('Nome inválido! Digite novamente.')
    nome = input('Digite o seu nome: ')
    print(nome)
    print('------------')

idade = input('Digite a sua idade: ')

while not idade.isdigit() or int(idade) < 0 or int(idade) > 100:
    print('Idade inválida! Digite novamente.')
    idade = input('Digite a sua idade: ')
    print('------------')

sexo = input('Digite o seu sexo[f/m]').strip().lower()

while sexo != 'f' and sexo != 'm':
    print('Sexo Inválido! Digite novamente')
    sexo = input('Digite o seu sexo[f/m]: ').strip().lower() #Põe o que o usiário digitar
    print('------------')

    
    