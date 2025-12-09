import turtle
turtle.Screen().bgcolor("lightblue")
turtle.Screen().setup(800,600)
polygon = turtle.Turtle()
number_of_sides = 4
side_length=50
angle = 360 / number_of_sides

for i in range(number_of_sides):
    polygon.forward(side_length)
    polygon.right(angle)
turtle.done()