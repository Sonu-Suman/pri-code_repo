from turtle import *


title("STAR")
hideturtle()
bgcolor('Black')
color("red", "yellow")
speed(10)

begin_fill()
while True:
    forward(250)
    left(177)
    if abs(pos()) < 1:
        break

end_fill()

done()