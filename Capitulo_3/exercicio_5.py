import math

v = float(input("Digite o valor inicial do investimento: "))
t = float(input("Digite a taxa de juro: "))
a = int(input("Digite o número de anos decorridos: "))

t = t / 100

valor_final = v * (1+t) ** a

periodo_valor_duplicado = math.log(2) / math.log(1 + t)

print(f"O valor final do investimento após {a} anos é: {valor_final:.2f}")
print(f"O período necessário para o valor do investimento duplicar é: {periodo_valor_duplicado:.2f} anos")