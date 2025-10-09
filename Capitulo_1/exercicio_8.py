import math

hamburguer_redondo = math.pi * (8.89/2)**2
hamburguer_quadrado = 7.62 * 7.62

if hamburguer_redondo > hamburguer_quadrado:
    print("O hambúrguer redondo tem mais área.")
    print(hamburguer_redondo - hamburguer_quadrado)
elif hamburguer_redondo < hamburguer_quadrado:
    print("O hambúrguer quadrado tem mais área.")
    print(hamburguer_quadrado - hamburguer_redondo)