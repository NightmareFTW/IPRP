# Chama a função do exercicio 4.1 [nome causa problemas ao importar]
'''
from Capitulo_4 import Exercicio_4.1
for n in range(1, 11):
    Exercicio_4.1(n)
    print('----------')
    print()
'''

# 2 ciclos encadeados

for n in range(1, 11):
    # ciclo da 4.1
    for i in range(1, 11):
        print(f'{n} x {i} = {n * i}')
    print('----------')
    print()