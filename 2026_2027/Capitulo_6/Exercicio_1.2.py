def pares_impares(lst):
    soma_pares = 0
    soma_impares = 0
    for num in lst:
        if num % 2 == 0:
            soma_pares += num
        else:
            soma_impares += num
    return (soma_pares, soma_impares)


print(pares_impares([1,4,7,9,3,2,8,5,6]))