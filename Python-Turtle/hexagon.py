import turtle
screen  = turtle.Screen()
root = screen.getcanvas().winfo_toplevel()  
root.attributes("-topmost", True)

franklin = turtle.Turtle()

franklin.speed(1)
franklin.shape('turtle')
franklin.pensize(2)

# draw a hexagram
franklin.penup() 
franklin.goto(-35, 0)
franklin.pendown()

for i in range(6):
    franklin.forward(70)
    franklin.left(60)


turtle.done ()