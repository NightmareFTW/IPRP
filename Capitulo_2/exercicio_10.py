import turtle

t = turtle.Turtle()
t.hideturtle()
t.speed(0)
turtle.bgcolor("lightgreen")


r = 120          # raio do círculo
tick_len = 12    # comprimento de cada marca (horas)
tick_start = r - tick_len
label_dist = r - 35  # distância onde aparecem os números

# Marcas das 12 horas e números
t.pensize(2)
t.color("red")
t.penup()
for i in range(12):
    angle = 90 - i * 30  # calcular o ângulo para cada hora
    
    # desenhar a marca: ir do centro até tick_start e desenhar tick_len para fora
    t.home()
    t.setheading(angle)
    t.forward(tick_start)
    t.pendown()
    t.forward(tick_len)
    t.penup()
    
    # escrever o número (12,1,2,...,11)
    hour = 12 if i == 0 else i
    t.home()
    t.setheading(angle)
    t.forward(label_dist)
    t.write(str(hour), align="center", font=("Arial", 12, "normal"))

turtle.done()