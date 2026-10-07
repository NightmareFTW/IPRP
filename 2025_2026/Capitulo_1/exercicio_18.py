def periodo_kepler(a_au):
    # Calcula o período orbital (anos) dado o semi-eixo maior a (em AU)
    return a_au ** 1.5

print("Distância média ao Sol (semi-eixo maior) em AU:")
a = input()
try:
    a = float(a)
    if a <= 0:
        print("O semi-eixo maior (AU) tem de ser positivo.")
    else:
        p = periodo_kepler(a)
        print("Período orbital ≈", round(p, 4), "anos")
except ValueError:
    print("Entrada inválida.")

print()
print("--- Tabela ---")
planetas = {
    "Mercúrio": 0.387, "Vénus": 0.723, "Terra": 1.000, "Marte": 1.524,
    "Júpiter": 5.203, "Saturno": 9.537, "Úrano": 19.191, "Neptuno": 30.06
}
print(f"{'Planeta':<10} {'a (AU)':>7} {'p (anos)':>9}")
for nome in planetas:
    a_au = planetas[nome]
    p = periodo_kepler(a_au)
    print(f"{nome:<10} {a_au:>7.3f} {p:>9.2f}")