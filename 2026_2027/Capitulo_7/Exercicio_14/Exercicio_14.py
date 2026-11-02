def palavras_mais_frequentes():
    f_ent = open("2026_2027\\Capitulo_7\\Exercicio_14\\texto.txt", "r")
    try:
        texto = f_ent.read().lower()
        for p in ".,;:!?\"":
            texto = texto.replace(p, "")
        palavras = texto.split()
        frequencia = {}
        for palavra in palavras:
            if palavra in frequencia:
                frequencia[palavra] += 1
            else:
                frequencia[palavra] = 1
        palavras_ordenadas = sorted(frequencia.items(), key=lambda x: x[1], reverse=True)
        return palavras_ordenadas[:10]
    except:
        return []
    f_ent.close()

print(palavras_mais_frequentes())