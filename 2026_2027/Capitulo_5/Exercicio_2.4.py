import turtle

t = 1
n_lados = 5
lado = 50
copias = 12

def rosacea(t, n_lados, lado, copias):
    for n in range(copias):
        #turtle.speed(100)
        for n in range(n_lados):
            turtle.forward(lado)
            turtle.left(360/n_lados)
        turtle.right(360/copias)
    turtle.done()


rosacea(t, n_lados, lado, copias)