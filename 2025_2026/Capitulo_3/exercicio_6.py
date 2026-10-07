import math

v = float(input("Digite o valor inicial do investimento: "))
t = float(input("Digite a taxa de juro: "))
a = int(input("Digite o número de anos decorridos: "))

t = t / 100
#n = 1
n = 12

valor_final = v * (1+(t/n)) ** (n*a)

print(f"O valor final do investimento após {a} anos é: {valor_final:.2f}")