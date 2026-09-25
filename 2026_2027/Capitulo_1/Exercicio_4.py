import math

# 1. Quantos ladrilhos são necessários?
area_sala = 7.2 * 4.8
area_ladrilho = 0.4 * 0.4

num_ladrilhos = area_sala / area_ladrilho

print(round(num_ladrilhos))

# 2. Os ladrilhos são vendidos em caixas de 10 e é prudente contar com 8% de desperdício (cortes e quebras). Quantas caixas deve comprar?

ladrilhos_extra = num_ladrilhos + (num_ladrilhos * 0.08)
num_caixas = (num_ladrilhos + ladrilhos_extra) / 10 


print(round(num_caixas))

# Compare o resultado de 7.2 * 4.8 / (0.4 * 0.4) com o de (7.2 / 0.4) * (4.8 / 0.4). Obtém exatamente o mesmo valor? Consegue explicar porquê?

# ...