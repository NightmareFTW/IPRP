numeros = ['5', '10', '15']

if(int(numeros[0]) > int(numeros[1]) and int(numeros[0]) > int(numeros[2])):
    print (int(numeros[0]), 'É o maior número')
elif(int(numeros[1]) > int(numeros[0]) and int(numeros[1]) > int(numeros[2])):
    print (int(numeros[1]), 'É o maior número')
else:
    print (int(numeros[2]), 'É o maior número')