numero = int(input())

if numero == 0:
    print ("nulo")
elif numero % 2 == 0 and numero > 0:
    print ("positivo e par")
elif numero % 2 != 0 and numero > 0:
    print ("positivo e ímpar")
elif numero % 2 == 0 and numero < 0:
    print ("negativo e par")
elif numero % 2 != 0 and numero < 0:
    print ("negativo e ímpar")