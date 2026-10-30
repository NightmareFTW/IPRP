palavras = ["roma", "amor", "ramo", "casa", "saca", "python"]

def anagramas():
    resultado = []
    for i in range(len(palavras)):
        for j in range(i + 1, len(palavras)):
            if sorted(palavras[i]) == sorted(palavras[j]):
                resultado.append((palavras[i], palavras[j]))
    return resultado

print(anagramas())