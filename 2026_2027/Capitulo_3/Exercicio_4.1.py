cidade = 'Coimbra'
destino = cidade
destino = destino + '!'

# cidade volta a "Coimbra"
cidade

print(cidade)
print(destino)

notas = [12, 15, 17]
copia = notas

# adiciona 20 ao fim da lista notas
copia.append(20)
notas

print(notas)
print(copia)

# copia passa a uma lista com apenas [0, 0], mas não afecta notas a este ponto
copia = [0, 0]
print(notas)