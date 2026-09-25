# 1.
tc_valores = [-40, 0, 37, 100]

print("1. Conversão de Celsius para Fahrenheit e Kelvin")
for tc in tc_valores:
    tf = (9 / 5) * tc + 32
    tk = tc + 273.15
    print(f"{tc}°C equivale a {tf:.2f}°F e {tk:.2f}K")

# 2.
print("\n2. Conversão de Fahrenheit para Celsius")
tf_exemplo = 100.0
tc_inverso = (tf_exemplo - 32) * (5 / 9)
print(f"{tf_exemplo}°F equivale a {tc_inverso:.2f}°C")

# 3.
tc_coincide = -40
tf_coincide = (9 / 5) * tc_coincide + 32
print(f"\n3. Temperatura de coincidência")
print(f"As escalas coincidem a {tc_coincide}°C ({tf_coincide}°F)")

# 4.
tc = 100
tf_errado = (9 // 5) * tc + 32
print(f"\n4. Resultado com 9 // 5")
print(f"Com 9 // 5, 100°C converte-se erradamente para {tf_errado}°F")