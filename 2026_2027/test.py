'''
print('Qual a sua altura (em metros)')
altura = float(input())
while altura <= 0:
    print('Qual a sua altura (em metros)')
    altura = float(input())
print('Qual o seu sexo (0 - Homem, 1- Mulher)')
sexo = int(input())
if sexo == 0:
    peso_ideal = (72.7 * altura) - 58
else:
    peso_ideal = (62.1 * altura) - 44.7
print('O seu peso ideal é', peso_ideal)
'''


