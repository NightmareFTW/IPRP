import turtle

#relógio analógico (por acabar)

turtle.penup()
turtle.goto(0, -210)
turtle.pendown()
turtle.circle(210)
turtle.penup()
turtle.goto(0,0)
turtle.pendown()
for i in range(12):
    turtle.penup()
    turtle.goto(0,0)
    turtle.setheading(90)
    turtle.right(i * 30)
    turtle.forward(180)
    turtle.pendown()
    turtle.forward(30)

turtle.hideturtle()
turtle.done()