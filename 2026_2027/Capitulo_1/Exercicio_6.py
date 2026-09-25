import math

# 1. Calcule a área do triângulo de lados 7, 8 e 9.

a = 7
b = 8
c = 9

s = (a + b + c) / 2

t = math.sqrt(s * (s - a) * (s - b) * (s - c))

print (s)
print (t)

# 2. A partir do valor obtido, determine a altura relativa ao lado de comprimento 9.

h = (2 * t) / c
print (h)

# 3. ...