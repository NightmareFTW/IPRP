import turtle

t = turtle.Turtle()
raio = 100
angulo = 60

def petala(t, raio, angulo):
    t.circle(raio, angulo)
    t.left(180 - angulo)
    t.circle(raio, angulo)
    t.left(180 - angulo)


def flor(t, n_petalas, raio, angulo):
    for dummy in range(n_petalas):
        petala(t, raio, angulo)
        t.left(360 / n_petalas)
        
petala(t, raio, angulo)
flor(t, 8, raio, angulo)
turtle.hideturtle()
turtle.done()
