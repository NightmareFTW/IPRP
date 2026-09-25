import math

r = 32
q = 28
preco_redonda = 12.90
preco_quadrada = 13.50

# Cálculo das áreas em cm^2
area_pizza_redonda = math.pi * pow((r / 2), 2)
area_pizza_quadrada = q * q

# 1.
if area_pizza_redonda > area_pizza_quadrada:
    print('1. A pizza redonda tem mais área')
else:
    print('1. A pizza quadrada tem mais área')

# 2. 
preco_redonda_cm = preco_redonda / area_pizza_redonda   
preco_quadrada_cm = preco_quadrada / area_pizza_quadrada 

if preco_redonda_cm < preco_quadrada_cm:
    print('2. A pizza redonda é mais barata por cm²')
else:
    print('2. A pizza quadrada é mais barata por cm²')

# 3.
maior_area = max(area_pizza_redonda, area_pizza_quadrada)
menor_area = min(area_pizza_redonda, area_pizza_quadrada)
percentagem_excesso = ((maior_area - menor_area) / menor_area) * 100
print(f'3. A maior pizza excede a menor em {percentagem_excesso:.2f}%')

# 4.
novo_preco_quadrada = 12.00
novo_preco_quadrada_cm = novo_preco_quadrada / area_pizza_quadrada

if preco_redonda_cm < novo_preco_quadrada_cm:
    print('4. A pizza redonda continua a ser a melhor escolha')
else:
    print('4. A pizza quadrada passa a ser a melhor escolha')