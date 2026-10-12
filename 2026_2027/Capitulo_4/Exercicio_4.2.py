palavra = str(input('Escreva uma palavra: '))

vogais = 0
consoantes = 0

for letra in palavra:
    if letra in ['a', 'e', 'i', 'o', 'u']:
        vogais = vogais + 1
    else:
        consoantes = consoantes + 1

print(f'Número de vogais: {vogais}')
print(f'Número de consoantes: {consoantes}')