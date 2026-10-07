'''
Crie uma função chamada sub_items que recebe três parâmetros: uma cadeia de ca-
racteres original, uma cadeia de caracteres items, e um tuplo de inteiros quantidades,
onde cada valor em quantidades representa a quantidade de vezes que um caractere
em items deve ser repetido na cadeia de caracteres final. A função deve então retor-
nar uma nova cadeia construída a partir da original, onde cada caractere presente em
items é substituído pelo mesmo caractere repetido o número de vezes correspondente em
quantidades. Se um caractere de original não estiver em items, ele deve ser incluído
na string final sem modificações. Analise os seguintes exemplos:

>>> sub_items("teste", "e" ,(4,))
teeeesteeee
>>> sub_items("batata", "ta" ,(2,3))
baaattaaattaaa
>>> sub_items("xbpto", "xbo" ,(2,0,4))
xxptoooo

'''
'''
caracteres_original = "teste"
caracteres_items = "e"
tuplo = (4,)


def sub_items(caracteres_original, caracteres_items, tuplo):
    resultado = ""
    for char in caracteres_original:
        if char in caracteres_items:
            index = caracteres_items.index(char)
            resultado += char * tuplo[index]
        else:
            resultado += char
    return resultado

resultado = sub_items(caracteres_original, caracteres_items, tuplo)
print (resultado)
'''

''''
Usando o módulo turtle, escreva um programa que permita desenhar a imagem apre-
sentada na Figura 1. 
Nota: O tamanho do lado das figuras desenhadas é sempre igual.
Soluções modulares serão valorizadas.
'''

import turtle

# Triangulos Pretos
turtle.begin_fill()
turtle.penup()
turtle.goto(0, 200)
turtle.pendown()
turtle.goto(0, -200)
turtle.goto(100, -100)
turtle.goto(-100, 100)
turtle.goto(0, 200)
turtle.end_fill()
turtle.penup()
turtle.goto(0,0)

# Triangulos Brancos
turtle.goto(-100, 100)
turtle.pendown()
turtle.goto(-100, -100)
turtle.goto(100, 100)
turtle.goto(100, -100)

turtle.done()