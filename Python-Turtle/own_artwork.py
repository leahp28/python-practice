import turtle
screen  = turtle.Screen()
root = screen.getcanvas().winfo_toplevel()  
root.attributes("-topmost", True)

franklin = turtle.Turtle()
franklin.speed(0.5)
franklin.shape('turtle')
franklin.pensize(2)
colors = ["red", "purple", "blue"]
for i in range(100):
  franklin.pencolor(colors[i % 3])
  franklin.circle(i * 1.5, 40)
turtle.done()
