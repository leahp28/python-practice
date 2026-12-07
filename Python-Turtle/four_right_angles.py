import turtle
screen  = turtle.Screen()
root = screen.getcanvas().winfo_toplevel()  
root.attributes("-topmost", True)

franklin = turtle.Turtle()

franklin.speed(1)

franklin.shape('turtle')
franklin.pensize(2)

# draw a right angle triangle
franklin.penup()
# first triangle 
franklin.goto(60, -30)
franklin.pendown()
franklin.pencolor("green")
franklin.forward(70) # a 
franklin.left(90)
franklin.forward(70) # b
franklin.left(135)
franklin.forward(98.99) # hypoteneuse

# go to position to draw second triangle
franklin.penup()
franklin.goto(40, -20)
franklin.setheading(0) # turns Franklin to point east
franklin.pendown()
# second triangle
franklin.pencolor("red") 
franklin.forward(70) # a 
franklin.left(90)
franklin.forward(70) # b
franklin.left(135)
franklin.forward(98.99) # hypoteneuse

# go to position to draw third triangle
franklin.penup()
franklin.goto(20, -10)
franklin.setheading(0) # turns Franklin to point east
franklin.pendown()
# Third triangle
franklin.pencolor("yellow") 
franklin.forward(70) # a 
franklin.left(90)
franklin.forward(70) # b
franklin.left(135)
franklin.forward(98.99) # hypoteneuse

# go to position to draw fourth triangle
franklin.penup()
franklin.goto(0, 0)
franklin.setheading(0) # turns Franklin to point east
franklin.pendown()
# Fourth triangle
franklin.pencolor("purple") 
franklin.forward(70) # a 
franklin.left(90)
franklin.forward(70) # b
franklin.left(135)
franklin.forward(98.99) # hypoteneuse

turtle.done()