def intercala(lista_1, lista_2, lista_3):
    i = 0
    j = 0
    while i < len(lista_1) and j < len(lista_2):
        if lista_1[i] < lista_2[j]:
            lista_3.append(lista_1[i])
            i += 1
        else:
            lista_3.append(lista_2[j])
            j += 1
    while i < len(lista_1):
        lista_3.append(lista_1[i])
        i += 1
    while j < len(lista_2):
        lista_3.append(lista_2[j])
        j += 1
    return lista_3

lista_1 = [1,4,9]
lista_2 = [2 ,3 ,10 ,11]
lista_3 = []

print(intercala(lista_1, lista_2, lista_3))