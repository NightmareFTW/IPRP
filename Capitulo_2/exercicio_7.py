import turtle

#Rosto
turtle.circle(100)

#Olho esquerdo
a = 0
turtle.penup()
turtle.setposition(-30, 120)
turtle.pendown()
turtle.color("black")
turtle.circle(10)
for i in range(0, 10):
    turtle.circle(a)
    a += 0.5
turtle.penup()

#Olho direito
turtle.setposition(30, 120)
turtle.pendown()
turtle.color("black")
turtle.circle(10)
for i in range(0, 10):
    turtle.circle(a)
    a -= 0.5
turtle.penup()

#Boca
turtle.setposition(-40, 70)
turtle.pendown()
turtle.color("black")
turtle.right(90)
turtle.circle(40, 180)
turtle.penup()

turtle.hideturtle()
turtle.done()