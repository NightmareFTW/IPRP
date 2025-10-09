def cads(cad, i):
    for k in range(len(cad)-i+1):
        print(cad[k:k+i])

cad = "Monty Python"
cads(cad, 3)