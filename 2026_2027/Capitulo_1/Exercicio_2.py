import math

distancia = 4.2465 * (9.4607 * pow(10, 12))

print ('A estrela encontra-se a ' + str(distancia) + ' km da Terra.')


# 1km -> 1 segundo (3.17*10^-8 anos)
# 40174862550000 km - > x

distancia_anos = 40174862550000 * (3.17 * pow(10, -8))

print('Demoraria ' + str(distancia_anos) + ' anos a percorrer essa distância.')
