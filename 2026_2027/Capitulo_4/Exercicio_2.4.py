"""
Escreva um programa que apresenta por ordem crescente três números
inteiros dados como entrada. Não pode usar nenhuma função ou método de
ordenação pré-definido de Python , nem ciclos.

Em que medida a sua solução minimiza o número de comparações? Compare
duas estratégias: (i) trocar sucessivamente pares de valores até estarem
ordenados; (ii) decidir directamente, por encadeamento de testes, qual das
seis ordens possíveis se verifica. Qual delas faz menos comparações no melhor
caso e no pior caso?
"""

# Estrategia (i): 3 comparacoes sempre.
def ordena3_trocas (a, b, c):
    if a > b:  # maior fica em b
        a, b = b, a
    if b > c:  # maior fica em c
        b, c = c, b
    if a > b:  # como b pode ter mudado, verificamos novamente
        a, b = b, a
    return a, b, c

# Estrategia (ii): 2 comparacoes no melhor caso, 3 no pior.
def ordena3_testes (a, b, c):
    if a <= b:  # a <= b entao vamos ver onde fica o c
        if b <= c:  # tudo em ordem
            return a, b, c
        elif a <= c:  # a < c < b
            return a, c, b
        else:  # a <= b e b > c e c > a, logo c < a < b
            return c, a, b
    else:  # a > b
        if a <= c:  # b < a < c
            return b, a, c
        elif b <= c:  # b < c < a
            return b, c, a
        else:  # nao e verdade que 
            return c, b, a

num1 = int(input("Número 1: "))
num2 = int(input("Número 2: "))
num3 = int(input("Número 3: "))
# Escolha da estrategia a utilizar
# Para este exemplo, vamos utilizar a estrategia (ii)
ordenados = ordena3_testes(num1, num2, num3)
print("Números ordenados:", ordenados)
# O minimo teorico e log2(3!) = log2(6) ~ 2.58, ou
# seja 3 comparacoes no pior caso – nenhuma estrategia pode fazer melhor.