def strsub(s, sub):
    resultado = s

    for c in sub:
        nova = ""
        removido = False

        for char in resultado:
            if (not removido) and (char == c):
                removido = True
            else:
                nova += char

        resultado = nova

    return resultado

s = strsub("Esta é a string 2", "Esta é a string 1")
print(s)