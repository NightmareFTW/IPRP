cad = input("Digite uma cadeia de caracteres: ")

def tira(cad):
    vogais = "aeiouAEIOU"
    nova = ''
    for i in range(len(cad)):
        if cad[i] in vogais:
            nova = nova + ' '
        else:
            nova = nova + cad[i]
    return nova

print(tira(cad))