vogais = 'aeiouAEIOU'

def conta_vogais(string):
    counts = {v: 0 for v in vogais}
    for ch in string:
        if ch in counts:
            counts[ch] += 1
    return counts

texto = input("Digite uma frase: ")
resultado = conta_vogais(texto)
for v in vogais:
    print(f"'{v}': {resultado[v]} vez(es)")