import turtle

turtle.bgcolor("blue")
turtle.shape("turtle")
turtle.color("red")

for i in range(80):
    turtle.stamp()
    turtle.right(15)
    turtle.penup()
    turtle.forward(i * 2)

turtle.done()