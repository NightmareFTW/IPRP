lst = [1,4,7,8,3,2,8,5,6]

def par_impar_soma(lst):
    soma_par = 0
    soma_impar = 0
    for num in lst:
        if num % 2 == 0:
            soma_par = soma_par + num
        else:
            soma_impar = soma_impar + num
    return soma_par, soma_impar

print(par_impar_soma(lst))