cadeia = "O rato roeu a rolha. O rato fugiu!"

# Devolver um dicionário com o número de ocorrências de cada palavra
def frequencias ():
    palavras = cadeia.split()
    contagem = {}
    for palavra in palavras:
        contagem[palavra] = contagem.get(palavra, 0) + 1
    return contagem

print(frequencias())
