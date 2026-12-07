import turtle
screen  = turtle.Screen()
root = screen.getcanvas().winfo_toplevel()  
root.attributes("-topmost", True)

franklin = turtle.Turtle()

franklin.speed(1)

franklin.shape('turtle')
franklin.pensize(2)

# draw an equilateral triangle
# first triangle
franklin.goto(0,0)
franklin.forward(50) # a 
franklin.left(120)
franklin.forward(50) # b
franklin.left(120)
franklin.forward(50) # c

# go to position to draw second triangle
franklin.penup()
franklin.setheading(0) # turns Franklin to point east
franklin.pendown()
# second triangle
franklin.forward(75) # base 
franklin.left(120)
franklin.forward(75) # up
franklin.left(120)
franklin.forward(75) # hypoteneuse

# go to position to draw third triangle
franklin.penup()
franklin.setheading(0) # turns Franklin to point east
franklin.pendown()
# Third triangle
franklin.forward(100) # base 
franklin.left(120)
franklin.forward(100) # up
franklin.left(120)
franklin.forward(100) # hypoteneuse

# go to position to draw fourth triangle
franklin.penup()
#franklin.goto(0, 0)
franklin.setheading(0) # turns Franklin to point east
franklin.pendown()
# Fourth triangle
franklin.forward(125) # base 
franklin.left(120)
franklin.forward(125) # up
franklin.left(120)
franklin.forward(125) # hypoteneuse

turtle.done()