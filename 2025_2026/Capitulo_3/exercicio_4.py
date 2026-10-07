import math

idade = int(input("Digite sua idade: "))

batimento_cardiaco_maximo = 163 + 1.16 * idade - 0.018 * idade ** 2

print(f"O seu batimento cardíaco máximo estimado é: {batimento_cardiaco_maximo:.2f} batimentos por minuto.")