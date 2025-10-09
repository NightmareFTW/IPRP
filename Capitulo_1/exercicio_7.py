import math

comprimento = float(input("Digite o comprimento de um dos lados do triângulo: "))
dist_vertice_oposto = float(input("Digite a distância do vértice oposto ao lado do comprimento digitado anteriormente: "))

area_triangulo = comprimento * dist_vertice_oposto / 2

print(f"A área do triângulo é {area_triangulo:.2f}.")