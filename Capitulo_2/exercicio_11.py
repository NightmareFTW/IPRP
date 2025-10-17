import turtle


#__1__
turtle.penup()
turtle.goto(0, 0)
turtle.pendown()
turtle.goto(-100,200)
turtle.goto(100,200)
turtle.goto(0,0)

#__2__
turtle.goto(200,0)
turtle.goto(100,200)
turtle.penup()
turtle.goto(0,0)
turtle.pendown()

#__3__
turtle.goto(100,-200)
turtle.goto(200,0)
turtle.penup()
turtle.goto(0,0)
turtle.pendown()

#__4__
turtle.goto(-100,-200)
turtle.goto(100,-200)
turtle.penup()
turtle.goto(0,0)
turtle.pendown()

#__5__
turtle.goto(-200,0)
turtle.goto(-100,-200)
turtle.penup()
turtle.goto(0,0)

#__6__
turtle.goto(-200,0)
turtle.pendown()
turtle.goto(-100, 200)
turtle.penup()
turtle.goto(0,0)
turtle.pendown()

turtle.hideturtle() 
turtle.done()