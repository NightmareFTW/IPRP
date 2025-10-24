import math

angulo = 1.0

n = int(input("Número de parcelas: "))

if n > 0:
    soma = 0.0
    for k in range(n):
        termo = ((-1) ** k) * angulo ** (2 * k + 1) / math.factorial(2 * k + 1)
        soma += termo
        print(f"Termo {k}: {termo:.6f}")
    print(f"Seno aproximado de {angulo:.6f} com {n} parcelas: {soma:.6f}")
