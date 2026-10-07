import math

G = 6.674 * pow(10, -11)
M_SOL = 1.989 * pow(10, 30)
AU = 149.597890 * pow(10, 9)
DIA = 1.392 * pow(10, 9)

SEGUNDOS_POR_DIA = 24 * 60 * 60
M_TRAPPIST = 0.0898 * M_SOL
M_TERRA = 5.972 * pow(10, 24)

# 1.
distancia_trappist = 0.02925 * AU
periodo_trappist_segundos = math.sqrt((4 * math.pi ** 2 * distancia_trappist ** 3) / (G * M_TRAPPIST))
periodo_trappist_dias = periodo_trappist_segundos / SEGUNDOS_POR_DIA
print("TRAPPIST-1e:", periodo_trappist_dias, "dias")

# 2.
periodo_terra_segundos = math.sqrt((4 * math.pi ** 2 * AU ** 3) / (G * M_SOL))
periodo_terra_dias = periodo_terra_segundos / SEGUNDOS_POR_DIA
erro_relativo = abs(periodo_terra_dias - 365) / 365 * 100
print("Sol-Terra:", periodo_terra_dias, "dias")
print("Erro relativo:", erro_relativo, "%")

# 3.
periodo_terra_com_massa_segundos = math.sqrt((4 * math.pi ** 2 * AU ** 3) / (G * (M_SOL + M_TERRA)))
periodo_terra_com_massa_dias = periodo_terra_com_massa_segundos / SEGUNDOS_POR_DIA
print("Sol-Terra considerando a massa da Terra:", periodo_terra_com_massa_dias, "dias")
print("A diferenca e muito pequena porque a massa da Terra e muito menor que a massa do Sol.")

# 4.
periodo_exoplaneta_segundos = 88 * SEGUNDOS_POR_DIA
distancia_exoplaneta_metros = ((periodo_exoplaneta_segundos ** 2 * G * M_SOL) / (4 * math.pi ** 2)) ** (1 / 3)
distancia_exoplaneta_au = distancia_exoplaneta_metros / AU
print("Distancia do exoplaneta:", distancia_exoplaneta_au, "AU")

