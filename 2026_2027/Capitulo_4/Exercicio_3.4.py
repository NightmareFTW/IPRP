inteiro = int(input("Escreva um inteiro positivo em base 10: "))

binario = ""
while inteiro > 0:
    binario = str(inteiro % 2) + binario
    inteiro = inteiro // 2
print("O número em base 2 é:", binario)