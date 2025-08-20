import turtle
screen= turtle.Screen()
screen.bgcolor("yellow")
screen.setup(500,600)
pen=turtle.Turtle()

for i in range(3):
    pen.forward(100)
    pen.left(120)
pen.penup()
pen.right(120)
pen.right(150)
pen.forward(50)
pen.right(90)
pen.pendown()
for i in range(3):
    pen.forward(100)
    pen.right(120)
turtle.done()