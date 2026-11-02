palavras = ["roma", "amor", "ramo", "casa", "saca", "python"]

def anagramas():
    resultado = []
    grupos = {}
    for i in range(len(palavras)):
        for j in range(i + 1, len(palavras)):
            if sorted(palavras[i]) == sorted(palavras[j]):
                chave = "".join(sorted(palavras[i]))
                if chave not in grupos:
                    grupos[chave] = set()
                grupos[chave].add(palavras[i])
                grupos[chave].add(palavras[j])
    for grupo in grupos.values():
        if len(grupo) > 1:
            resultado.append(tuple(grupo))
    return resultado  

print(anagramas())