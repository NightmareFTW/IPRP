numero = input("Escreva um número inteiro (positivo, negativo ou zero): ")

if(int(numero) == 0):
    print("Zero")
elif(int(numero) < 0):
    print("Número negativo")
else:
    print("Número positivo")