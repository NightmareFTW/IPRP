import math

angulo = 1.0

n = int(input("Número de parcelas: "))

if n > 0:
    soma = 0.0
    for i in range(n):
        termo = ((-1) ** i) * angulo ** (2 * i + 1) / math.factorial(2 * i + 1)
        soma += termo
        print(f"Termo {i + 1}: {termo:.6f}")
    print(f"Seno aproximado de {angulo:.6f} com {n} parcelas: {soma:.6f}")