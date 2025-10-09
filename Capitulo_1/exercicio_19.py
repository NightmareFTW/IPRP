import math

# Constante gravitacional
G = 6.67e-11  # N m^2 / kg^2
SEGUNDOS_POR_ANO = 60 * 60 * 24 * 365.25

def periodo_orbital(a_m: float, M1: float, M2: float = 0) -> float:
    """
    Calcula o período orbital em anos, segundo a formulação de Newton.
    
    a_m : semi-eixo maior da órbita (m)
    M1  : massa do corpo central (kg)
    M2  : massa do corpo secundário (kg, default 0)
    """
    p2 = (4 * math.pi**2 / (G * (M1 + M2))) * (a_m**3)
    p = math.sqrt(p2)  # em segundos
    return p / SEGUNDOS_POR_ANO

if __name__ == "__main__":
    # Exemplo: Gliese 581 (estrela anã vermelha)
    # Massa ~ 0.31 massas solares
    MASSA_SOL = 1.989e30  # kg
    M_gliese581 = 0.31 * MASSA_SOL

    # Planeta Gliese 581 c
    a_AU = 0.073  # semi-eixo maior em UA
    AU_m = 1.496e11  # metros
    a_metros = a_AU * AU_m

    periodo = periodo_orbital(a_metros, M_gliese581)
    print(f"Período orbital ≈ {periodo:.3f} anos")
