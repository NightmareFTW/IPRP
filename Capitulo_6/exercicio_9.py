import turtle

# Gera Comandos
sequencia = ['D', 'A', 'E', 'A', 'D', 'A', 'A', 'E']

def gera_comandos(n):
    if n <= 0:
        return []
    comandos = []
    for i in range(n):
        comandos.append(sequencia[i % len(sequencia)])
    return comandos

# Navegar
def navega(comandos, tartaruga):
    step = 50
    angle = 90
    tartaruga.pensize(2)

    tartaruga.penup()
    tartaruga.dot(12, "green")   # ponto de início
    tartaruga.pendown()

    for c in comandos:
        if c == 'E':
            tartaruga.left(angle)
        elif c == 'D':
            tartaruga.right(angle)
        elif c == 'A':
            tartaruga.forward(step)
        elif c == 'R':
            tartaruga.backward(step)

    tartaruga.penup()
    tartaruga.dot(12, "red")     # ponto de chegada
    tartaruga.pendown()

# Programa principal
def main_tarta(n):
    screen = turtle.Screen()
    tartaruga = turtle.Turtle()
    comandos = gera_comandos(n)
    navega(comandos, tartaruga)
    screen.exitonclick()

if __name__ == "__main__":
    main_tarta(8)
