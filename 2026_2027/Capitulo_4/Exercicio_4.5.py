# [Número de Neper] Primeira versão
import math

i = int(input('Introduza um valor para i: '))
e = 0

for j in range(i + 1):
    e = e + 1 / math.factorial(j)

print(e)

# [Número de Neper] Segunda versão usando precisão como critério de paragem
import math

epsilon = float(input('Introduza o valor de epsilon: '))
e = 0
termo = 1
i = 0
while termo > epsilon:
    e += termo
    i += 1
    termo /= i

print(e)
print(f'Número de parcelas necessárias: {i}')   