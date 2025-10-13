import random

def dados(tentativas):
    conta = 0

    for _ in range(tentativas):
        numero = random.randint(1, 6)
        print(numero)
        if numero % 2 == 0:
            conta = conta + 1
    return conta/tentativas

numero_lancamentos = int(input("Número de lançamentos: "))
print(dados(numero_lancamentos))