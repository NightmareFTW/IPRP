import turtle

# Preparação
t = turtle.Turtle()
turtle.bgcolor("yellow")
t.shape("turtle")
t.color("black")
t.fillcolor("black")

r_inner = 25
r_outer = 100
extent = 60
starts = [-120, 0, 120]

# Círculo central
t.up()
t.goto(0, -r_inner + 5)   # posiciona para desenhar o círculo centrado em (0,0)
t.down()
t.begin_fill()
t.circle(r_inner -5)
t.end_fill()
t.up()

# Setores (3 partes do símbolo)
for start in starts:
    t.home()
    t.setheading(start)
    t.forward(r_outer)          # ir para a borda exterior no ângulo 'start'
    t.setheading(start + 90)
    t.down()
    t.begin_fill()
    t.circle(r_outer, extent)   # arco exterior
    t.up()
    end_angle = start + extent
    t.setheading(end_angle + 180)
    t.forward(r_outer - r_inner)  # ir para a borda interior
    t.setheading(end_angle + 90)
    t.down()
    t.circle(r_inner, -extent)  # arco interior (sentido contrário)
    t.end_fill()
    t.up()

t.hideturtle()
turtle.done()
