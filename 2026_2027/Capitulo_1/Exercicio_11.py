# 1.
x1 = 1.5
x2 = -2
x3 = 1 / 3

p1 = (2 * x1 * x1 * x1 * x1) - (3 * x1 * x1 * x1) + (x1 * x1) - (5 * x1) + 7
p2 = (2 * x2 * x2 * x2 * x2) - (3 * x2 * x2 * x2) + (x2 * x2) - (5 * x2) + 7
p3 = (2 * x3 * x3 * x3 * x3) - (3 * x3 * x3 * x3) + (x3 * x3) - (5 * x3) + 7

print(p1)
print(p2)
print(p3)

# 2.
print("A forma direta faz 10 multiplicacoes.")

# 3.
p1_encadeado = (((2 * x1 - 3) * x1 + 1) * x1 - 5) * x1 + 7
p2_encadeado = (((2 * x2 - 3) * x2 + 1) * x2 - 5) * x2 + 7
p3_encadeado = (((2 * x3 - 3) * x3 + 1) * x3 - 5) * x3 + 7

print(p1_encadeado)
print(p2_encadeado)
print(p3_encadeado)
print("A forma encadeada faz 4 multiplicacoes.")