#setting the painting
import turtle
turt = turtle.Turtle()
# setting the the turtle body
turt.shape("turtle")
# front of the house
#roof of front of the house
turt.fd(100)
turt.lt(120)
turt.fd(100)
turt.lt(120)
turt.fd(100)
turt.lt(30)
# wall of front of the house
turt.fd(100)
turt.lt(90)
turt.fd(100)
turt.lt(90)
turt.fd(100)
# side of the house
#roof of side of the house
turt.penup()
turt.goto(50,90)
turt.rt(30)
turt.pendown()
turt.fd(100)
# wall of side of the side of the house
turt.lt(10)
turt.fd(100)
turt.done()
