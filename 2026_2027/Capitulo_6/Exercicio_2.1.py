def sem_repetidos(lista):
    for i in lista[:]:
        if(lista.count(i) > 1):
            lista.remove(i)
    return lista

lista = [3, 1, 3, 7, 1, 9, 7]
print(sem_repetidos(lista))