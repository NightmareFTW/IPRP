import turtle

turtle.bgcolor("black")
turtle.shape("turtle")
turtle.color("red")

lados = [3, 4, 5, 6, 8]
raio = 60

turtle.penup()
turtle.setposition(-200, 0)
turtle.pendown()

for n in lados:
    turtle.circle(raio, steps=n)
    turtle.penup()
    turtle.forward(2 * raio + 20)
    turtle.pendown()

turtle.hideturtle()
turtle.done()