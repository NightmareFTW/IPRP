votos = ["ana","rui","ana","zoe","rui","ana"]

def apura(votos):
    resultado = []
    contagem = {}
    for voto in votos:
        if voto in contagem:
            contagem[voto] += 1
        else:
            contagem[voto] = 1
    max_votos = max(contagem.values())
    for candidato, qtd in contagem.items():
        if qtd == max_votos:
            resultado.append(candidato)
    return resultado, contagem

print(apura(votos))