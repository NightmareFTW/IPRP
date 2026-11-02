def listar_numeros():
    f_ent = open("2026_2027\\Capitulo_7\\Exercicio_9\\medidas.txt", "r")
    
    try:
        texto = f_ent.read()
        numeros = []
        for palavra in texto.split():
            try:
                numeros.append(float(palavra))
            except ValueError:
                continue
        return numeros
    
    
    except:
        return []
    f_ent.close()

print(listar_numeros())