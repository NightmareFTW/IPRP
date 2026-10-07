import math

a = float(input("Digite o valor de a: "))
b = float(input("Digite o valor de b: "))
c = float(input("Digite o valor de c: "))

s = ((a + b + c) / 2)

area = math.sqrt((s * (s - a) * (s - b) * (s - c)))

print("A area do triangulo e: ", area)