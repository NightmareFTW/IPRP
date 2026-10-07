# Jorge Diogo Pessoa Borges - 2025128398

frase = input()
print("")

palavras = frase.split()
contador_palavras = {}

# Contar número de ocorrências de cada palavra

for palavra in palavras:
    if palavra in contador_palavras:
        contador_palavras[palavra] += 1
    else:
        contador_palavras[palavra] = 1
    #print(contador_palavras)

# Determinar qual a que teve um maior número de ocorrências e dar print

maior_contagem = 0
primeira_palavra = ""

for palavra, contagem in contador_palavras.items():
    if contagem > maior_contagem:
        maior_contagem = contagem
        primeira_palavra = palavra

print(primeira_palavra, "\n")