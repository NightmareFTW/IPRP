def soma_cumulativa_b(lista):
    lista_aux = list()
    for i in range(len(lista)):
        lista_aux.append(sum(lista[:i+1]))
    return lista_aux

print(soma_cumulativa_b([1,2,3,4,5]))