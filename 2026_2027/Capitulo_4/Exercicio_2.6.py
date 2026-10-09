numeros = [int(input("Digite o primeiro número: ")), int(input("Digite o segundo número: ")), int(input("Digite o terceiro número: "))]

if numeros[0] > numeros[1]:
    if numeros[0] > numeros[2]:
        if numeros[1] > numeros[2]:
            print(numeros[2], numeros[1], numeros[0])
        else:
            print(numeros[1], numeros[2], numeros[0])
    else:
        print(numeros[1], numeros[0], numeros[2])
else:
    if numeros[1] > numeros[2]:
        if numeros[0] > numeros[2]:
            print(numeros[2], numeros[0], numeros[1])
        else:
            print(numeros[0], numeros[2], numeros[1])
    else:
        print(numeros[0], numeros[1], numeros[2])