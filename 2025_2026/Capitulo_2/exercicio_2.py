import turtle

#a = 100
#b = 144

#for i in range(0, 50):
#       turtle.forward(a)
#       turtle.right(b)
#       a -= 10 and a > 0

def estrela_espiral(tarta, repete, incremento):
    for i in range(repete):
        tarta.forward(i * incremento)
        tarta.right(144)

estrela_espiral(turtle, 20, 5)