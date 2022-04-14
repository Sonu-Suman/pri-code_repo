import turtle as t



t.speed(10)
t.bgcolor("black")
t.pencolor('green')
t.penup()
t.goto(0, 280)
t.pendown()
a = 0
b =0
t.hideturtle()

while True:
    t.forward(a)
    t.right(b)
    a += 3
    b += 1
    if b == 210:
        break

t.done()
