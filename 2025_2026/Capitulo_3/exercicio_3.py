import math

alt = float(input("Digite a altura: "))
graus = float(input("Digite o angulo em graus: "))

radianos = (math.pi / 180) * graus

comp = alt / math.sin(radianos)

print("O comprimento da rampa e: ", comp)