import turtle
screen  = turtle.Screen()
root = screen.getcanvas().winfo_toplevel()  
root.attributes("-topmost", True)
screen.bgcolor("black")
franklin = turtle.Turtle()

franklin.speed(0.25)

franklin.shape('turtle')
franklin.pensize(4)

colors = ["red", "yellow", "orange", "green", "cyan", \
          "blue", "indigo", "purple", "magenta"]
for i in range(90):
  franklin.pencolor(colors[i % 9])
  franklin.circle(i * 1, 40)
franklin.penup()
franklin.goto(0,-90)
franklin.pensize(6)
franklin.pencolor("white")
franklin.setheading(0)
franklin.pendown()
franklin.right(90)
franklin.forward(125)
turtle.done()
