populacao_a = 80000
taxa_crescimento_a = 0.03  # 3% / 100
populacao_b = 200000
taxa_crescimento_b = 0.015  # 1.5% / 100
ano = 0

print('Valor da população A = ', populacao_a)
print('------------')
print('Valor da população B = ',populacao_b)
print('------------')

while populacao_a <= populacao_b:

      populacao_a += populacao_a * taxa_crescimento_a
      print('Taxa de crescimento A = ',populacao_a)
      print('------------')

      populacao_b += populacao_b * taxa_crescimento_b
      print('Taxa de crescimento B = ',populacao_b)
      print('------------')

      ano += 1

      print(f'Ano = {ano} : população a = {int (populacao_a)}, população b = {int (populacao_b)}')

      """
      5. Altere o programa anterior permitindo ao usuário informar as populações e as taxas de crescimento iniciais. 
      Valide a entrada e permita repetir a operação.
      
      """