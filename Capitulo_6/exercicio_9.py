import turtle

#Gera Comandos
# Esquerda = 'E', Direita = 'D', Avançar = 'A', Recuar = 'R'

sequencia = ['E', 'D', 'A', 'R', 'E', 'A', 'D', 'R']

def gera_comandos(n):    
    for i in range(sequencia + 1):
        if i > 0:
            if sequencia[i] == 'E':
                turtle.left(100)
            elif sequencia[i] == 'D':
                turtle.right(100)
            elif sequencia[i] == 'A':
                turtle.forward(100)
            elif sequencia[i] == 'R':
                turtle.backward(100)
        elif i == 0:
            turtle.color('red')
            turtle.circle(50)



#Navegar

def main_tarta(n):
    tartaruga = turtle.Turtle()
    comandos = gera_comandos(n)
    navega(comandos, tartaruga)
    turtle.exitonclick()
