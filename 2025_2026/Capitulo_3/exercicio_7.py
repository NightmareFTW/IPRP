import math   

a = float(input("Digite o numero de objectos do tipo a: "))
b = float(input("Digite o numero de objectos do tipo b: "))

p1 = a / (a+b)
p2 = b / (a+b)

H = - (p1 * math.log2(p1)) - (p2 * math.log2(p2))

print("O nível de desordem é de ", H)