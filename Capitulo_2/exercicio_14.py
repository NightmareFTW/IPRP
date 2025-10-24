import turtle

t = turtle.Turtle()
t.pensize(2)
t.color("black")

# quantos quadrados, tamanho inicial e aumento por quadrado
n = 6
tamanho_inicial = 20
aumento = 20

for i in range(n):
    tamanho = tamanho_inicial + i * aumento

    # posiciona no canto superior-esquerdo do quadrado centrado na origem
    t.penup()
    t.goto(-tamanho / 2, tamanho / 2)
    t.pendown()

    # desenha o quadrado
    for n in range(4):
        t.forward(tamanho)
        t.right(90)

turtle.hideturtle()
turtle.done()