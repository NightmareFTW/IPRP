'''
Escreva um programa que calcula um valor aproximado de e usando o número
de parcelas como parâmetro. Note que não precisa de recalcular o factorial
em cada iteração: cada termo obtém-se do anterior.
Escreva depois uma segunda versão que usa a precisão como critério de
paragem, isto é, que termina quando a última parcela somada for inferior
a um dado ε. Qual das duas versões precisa de um ciclo while? Quantas
parcelas são necessárias para e = 10−10?
'''

# [Número de Neper] Primeira versão
import math

i = int(input('Introduza um valor para i: '))
e = 0

for j in range(i + 1):
    e = e + 1 / math.factorial(j)

print(e)

# [Número de Neper] Segunda versão usando precisão como critério de paragem
import math

epsilon = float(input('Introduza o valor de ε: '))
e = 0
termo = 1
i = 0
while termo > epsilon:
    e += termo
    i += 1
    termo /= i

print(e)
print(f'Número de parcelas necessárias: {i}')   