def periodo_kepler(a_au: float) -> float:
    """Devolve o período orbital (anos) dado o semi-eixo maior a (em AU)."""
    if a_au <= 0:
        raise ValueError("O semi-eixo maior (AU) tem de ser positivo.")
    return a_au ** 1.5

if __name__ == "__main__":
    try:
        a = float(input("Distância média ao Sol (semi-eixo maior) em AU: "))
        p = periodo_kepler(a)
        print(f"Período orbital ≈ {p:.4f} anos")
    except ValueError as e:
        print("Entrada inválida:", e)

    # Tabela de validação rápida (valores aproximados conhecidos)
    print("\n--- Tabela ---")
    planetas = {
        "Mercúrio": 0.387, "Vénus": 0.723, "Terra": 1.000, "Marte": 1.524,
        "Júpiter": 5.203, "Saturno": 9.537, "Úrano": 19.191, "Neptuno": 30.06
    }
    print(f"{'Planeta':<10} {'a (AU)':>8} {'p (anos)':>10}")
    for nome, a_au in planetas.items():
        print(f"{nome:<10} {a_au:>8.3f} {periodo_kepler(a_au):>10.2f}")