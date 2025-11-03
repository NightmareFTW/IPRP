from turtle import *

RAD = 100     # raio principal
RAD2 = RAD / 2  # metade do raio
RAD6 = RAD / 6  # um sexto do raio

degrees()  # usar graus em vez de radianos
# Desenhar o círculo grande, metade preenchida a preto
fillcolor('black')
begin_fill()
circle(RAD, 180)
end_fill()
circle(RAD, 180)

# Desenhar o semi-círculo preto mais pequeno (na parte superior)
left(180)
penup()
goto(0, RAD)
pendown()
begin_fill()
circle(RAD2, 180)
end_fill()

# Desenhar o semi-círculo branco por cima do anterior
penup()
goto(0, RAD)
pendown()
fillcolor('white')
begin_fill()
circle(RAD2, 180)
end_fill()

# Desenhar os círculos mais pequenos (olhos do símbolo)
penup()
goto(0, RAD2 + RAD6)  
begin_fill()
circle(RAD6) 
end_fill()

fillcolor('black')
goto(0, 2 * (RAD - RAD6))
begin_fill()
circle(RAD6)
end_fill()

hideturtle()
done()