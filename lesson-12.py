import turtle
screen= turtle.Screen()
screen.bgcolor("yellow")
screen.setup(500,600)
pen=turtle.Turtle()
sides=8
angle=360/sides
for i in range(sides):
    pen.forward(100)
    pen.left(angle)
turtle.done()
