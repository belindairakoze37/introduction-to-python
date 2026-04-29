import turtle
#What this program does,It draws the Olympic rings (5 colored circles arranged in a pattern)
# object tr for turtle
# This creates your drawing tool (the “pen”).
tr = turtle.Turtle() # tr is an alias for the library turtle.It is an object (a turtle pen) created from the turtle module.
#turtle = the factory 🏭
#tr = the pen you are using ✏️

#Set pen thickness. in that it Makes the lines thicker (size 5)
tr.pensize(5) 

tr.color("blue")# change color blue
tr.penup()# move without drawing
tr.goto(-110, -25) # goto(x,y) move to the position(like coordinates on the graph)
tr.pendown()# put the pen down and start drawing
tr.circle(45) # draw a circle with radius 45 

tr.color("black")
tr.penup()
tr.goto(0, -25)
tr.pendown()
tr.circle(45)

tr.color("red")
tr.penup()
tr.goto(110, -25)
tr.pendown()
tr.circle(45)

tr.color("yellow")
tr.penup()
tr.goto(-55, -75)
tr.pendown()
tr.circle(45)

tr.color("green")
tr.penup()
tr.goto(55, -75)
tr.pendown()
tr.circle(45)