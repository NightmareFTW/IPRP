'''
cifra = {'a': ('a', 'e'), 'b': 'x', 'c': ('c', 'c', 'c')}
texto = "abcad"

#output: aexcccaed

def encriptar_texto(texto, cifra):
    texto_encriptado = ""
    for char in texto:
        if char in cifra:
            valor = cifra[char]
            if isinstance(valor, tuple):
                texto_encriptado += "".join(valor)
            else:
                texto_encriptado += valor
        else:
            texto_encriptado += char
    return texto_encriptado

print(encriptar_texto(texto, cifra))

'''

import turtle

#rectangulo
turtle.penup()
turtle.goto(0,0)
turtle.goto(-250,0)
turtle.pendown()
turtle.goto(250,0)
turtle.goto(250,100)
turtle.goto(-250,100)
turtle.goto(-250,0)

# Divisão por quadrados
turtle.penup()
turtle.goto(-150,0)
turtle.pendown()
turtle.goto(-150,100)
turtle.penup()
turtle.goto(-50,0)
turtle.pendown()
turtle.goto(-50,100)
turtle.penup()
turtle.goto(50,0)
turtle.pendown()
turtle.goto(50,100)
turtle.penup()
turtle.goto(150,0)
turtle.pendown()
turtle.goto(150,100)
turtle.penup()

# 
turtle.begin_fill()
turtle.goto(-200,100)
turtle.pendown()
turtle.goto(200,100)
turtle.goto(200,200)
turtle.goto(-200,200)
turtle.goto(-200,100)
turtle.end_fill()


















