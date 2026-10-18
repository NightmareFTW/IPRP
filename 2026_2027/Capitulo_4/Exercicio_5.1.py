# Chama a função do exercicio 4.1 [nome causa problemas ao importar]
#


def tabuada()
n = int(input('Introduza um inteiro entre 1 e 10: '))
for i in range(1, 11):
    print(f'{n} x {i} = {n * i}')

for n in range(1, 11):
    tabuada(n)
    n += 1
    print('----------')
    print()


# 2 ciclos encadeados

for n in range(1, 11):
    # ciclo da 4.1
    for i in range(1, 11):
        print(f'{n} x {i} = {n * i}')
    print('----------')
    print()