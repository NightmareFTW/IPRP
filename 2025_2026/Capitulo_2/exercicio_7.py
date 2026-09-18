import turtle

# Rosto
turtle.penup()
turtle.setposition(0, -100)
turtle.pendown()
turtle.color("black")
turtle.circle(100)

# Olho esquerdo
turtle.penup()
turtle.setposition(-35, 35)
turtle.pendown()
turtle.begin_fill()
turtle.circle(10)
turtle.end_fill()

# Olho direito
turtle.penup()
turtle.setposition(35, 35)
turtle.pendown()
turtle.begin_fill()
turtle.circle(10)
turtle.end_fill()

# Boca (meia circunferência)
turtle.penup()
turtle.setposition(-40, -20)
turtle.setheading(-60)
turtle.pendown()
turtle.circle(40, 120)

turtle.hideturtle()
turtle.done()