import turtle

# turtle pen shape
turtle.shape(name="square")

# turtle shape mode
turtle.resizemode(rmode="user")

# turtle shape size
turtle.shapesize(stretch_wid=0.1, stretch_len=0.5, outline=1)

# turtle pen color
# turtle pen write color
turtle.pen(fillcolor="yellow", pencolor="red", pensize=6)

# fill color in ready shape
turtle.fillcolor("yellow")

# turtle fill color start in shape
turtle.begin_fill()

# turtle pen speed
turtle.speed(3)

# turtle pen rotating in own axis
turtle.degrees(360)

# turtle background color
# if you are not assign any color in background color then it white color
turtle.bgcolor("black")

# turtle make shape
turtle.circle(120, -360, steps=6)

# your making shape this command undo
# turtle.undo()

# turtle end fill color in your making shape
turtle.end_fill()

# Rotate the shape who making you
# I am not observe any difference for this function
turtle.settiltangle(150)

# if you are writing in type of text on turtle board then this run for you
turtle.write("JAI SHRI KRISHN", move=False, align="right", font=("Arial", 21, "normal"))

# If your work is done in turtle module then this last line assign that
turtle.done()