def dicionario():

    autor = {"php":"Rasmus Lerdorf", "perl":"Larry Wall", 
        "tcl":"John Ousterhout", "awk":"Brian Kernighan",
        "java":"James Gosling", "parrot":"Simon Cozens",
        "python":"GuidovanRossum", "xpto":"zxcv"}

# Acrescentar um elemento ao dicionário
    autor.update({'IDK':'Unknown'})
    return autor

# Alterar o autor do python para "Guido van Rossum"
    autor['python'] = "Guido van Rossum"
    return autor

# Remover o elemento com chave "xpto"
    autor.pop('xpto', None)
    return autor

# Saber quantos elementos tem o dicionário
    return len(autor)

# Verificar se existe uma entrada para "c++"
    return autor.get('c++', None)

# Obter a lista das linguagens, por ordem alfabética
    return sorted(autor.keys())

print(dicionario())