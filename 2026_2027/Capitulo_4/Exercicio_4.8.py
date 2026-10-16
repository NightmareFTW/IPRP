s = input('Introduza o seu NIF: ')
nif = [int(c) for c in s]
soma = 0

for i in range(8):
    soma += int(nif[i]) * (9 - i)
resto = soma % 11

dummy = 0 

if resto == 0 or resto == 1:
    dummy = 0
else:
    dummy = 11 - resto


if dummy == int(nif[8]):
    print('NIF válido')
else:
    print('NIF inválido')