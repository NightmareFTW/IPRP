# Padrão A

def triangulo(n):
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print(j, end=' ')
        print()

n = int(input("Número de linhas: "))
triangulo(n)

# Padrão B

def triangulo_invertido(n):
    for i in range(n, 0, -1):
        for j in range(1, i + 1):
            print(j, end=' ')
        print()

n = int(input("Número de linhas: "))
triangulo_invertido(n)


# Padrão C

def triangulo_alinhado_direita(n):
    for i in range(1, n + 1):
        for k in range(n - i):
            print(" ", end=' ')
        for j in range(i, 0, -1):
            print(j, end=' ')
        print()

n = int(input("Número de linhas: "))
triangulo_alinhado_direita(n)