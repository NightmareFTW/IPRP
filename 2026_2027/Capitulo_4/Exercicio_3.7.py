inteiro = int(input('Escreva um inteiro: '))
contador = 0

while (int(inteiro) % 2 != 0):
    inteiro = inteiro // 2
    contador = contador + 1

if (int(contador) == 2):
    print ('O número escolhido é primo.')
else:
    print (f'O número não é primo e o menor divisor é o ' + str(inteiro))



# Melhoramento da solução

import math

inteiro = int(input('Escreva um inteiro: '))
contador = 0

while (int(inteiro) % 2 != 0):
    inteiro = inteiro // 2
    contador = contador + 1

if (int(contador) == 2):
    print ('O número escolhido é primo.')
else:
    print (f'O número não é primo e o menor divisor é o ' + str(inteiro))