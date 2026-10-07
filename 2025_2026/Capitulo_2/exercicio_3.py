import turtle as turtle_module
import random

screen = turtle_module.Screen()
screen.title("Simple Random Walk")
screen.bgcolor("black")

turtle = turtle_module.Turtle()
turtle.speed(3)       # velocidade da tartaruga

colors = ["red", "green", "blue", "orange", "purple", "yellow"]

# fazer 200 passos pequenos aleatórios
for _ in range(200):
    turtle.color(random.choice(colors))       # escolher uma cor
    turtle.setheading(random.randint(0, 359)) # escolher uma direção
    turtle.forward(100)                       # avançar

screen.exitonclick()
