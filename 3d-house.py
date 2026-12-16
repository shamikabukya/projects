#setting the painting
import turtle
import time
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
turt.rt(90)
turt.pendown()
turt.fd(150)

# wall of side of the side of the house
turt.rt(70)
turt.fd(80)
# wall and floor of the side of the house
turt.rt(20)
turt.fd(110)
turt.rt(90)
turt.fd(120)
turt.penup()
turt.goto(-10,0)
turt.rt(180)
turt.fd(100)
turt.pendown()
turt.fd(130)
time.sleep(20)
turt.done()