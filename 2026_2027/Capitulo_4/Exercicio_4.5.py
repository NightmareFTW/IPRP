# Primeira versão
import math

i = int(input('Introduza um valor para i: '))
e = 0

for j in range(i + 1):
    e = e + 1 / math.factorial(j)

print(e)

# Segunda versão usando precisão como critério de paragem

