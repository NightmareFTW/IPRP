'''
Numa unidade curricular, o registo de presenças de cada estudante é guardado como uma sequência de letras, uma por aula, pela ordem em que as aulas decorreram:

P — presente;
F — falta;
J — falta justificada.
Para poupar espaço, o registo é compactado: cada bloco de letras iguais consecutivas é substituído pelo número de repetições seguido da letra.

Por exemplo, o registo PPPFFJPPPP tem um bloco de 3 P, depois 2 F, depois 1 J e por fim 4 P, pelo que a versão compactada é 3P2F1J4P. Repare que uma letra isolada também leva o número 1 e que o número de repetições pode ter mais do que um dígito (por exemplo, PPPPPPPPPPPP → 12P).

Desenvolva um programa que leia um registo de presenças e imprima no ecrã a sua versão compactada.

Pode assumir que o registo tem pelo menos uma letra e é formado apenas pelas letras maiúsculas P, F e J, sem espaços.

O programa deverá ler o registo diretamente do teclado, i.e., através do método input(), e imprimir (fazer print) do resultado no ecrã.

Exemplo: se a entrada for PFFFJJ, o programa deverá imprimir 1P3F2J.

For example:

Input	Result
PPPFFJPPPP
3P2F1J4P
P
1P
FFFFFFFFFFFF
12F



'''

registo = input()

resultado = ""
contador = 1

for i in range(1, len(registo)):
    if registo[i] == registo[i - 1]:
        contador += 1
    else:
        resultado += str(contador) + registo[i - 1]
        contador = 1

resultado += str(contador) + registo[-1]

print(resultado)