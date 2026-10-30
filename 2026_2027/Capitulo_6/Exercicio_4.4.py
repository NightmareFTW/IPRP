
cadeia = "agora e que vao ser elas , Ai , Ai!"

# Dado um texto, constrói um dicionário com as posições em que ocorrem as vogais.    
def posicoes(palavra):
    vogais = "aeiouAEIOU"
    posicoes = {}
    for i, letra in enumerate(palavra):
        if letra in vogais:
            if letra not in posicoes:
                posicoes[letra] = []
            posicoes[letra].append(i)
    return posicoes

print(posicoes(cadeia))