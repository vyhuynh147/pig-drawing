'''
pig
head
right ear
left ear
nostrils
left eye
right eye
'''
from turtle import *
#set up make screen smaller
setup(400,400)
pensize(4)

#use color
outline_color = "black" 
fill_color ="pink"

#head
penup()
goto(0, -80)
pendown()
color(outline_color, fill_color)
begin_fill()
circle(80)
end_fill()

#right ear 
penup()
goto(60, 60)
pendown()
begin_fill()
circle(25)
end_fill()

#left ear
penup()
goto(-60, 60)
pendown()
begin_fill()
circle(25)
end_fill()

#nose
penup()
goto(0,-20)
pendown()
begin_fill()
circle(30)
end_fill()

#nostrils
color("black")
penup()
goto(-10,-5)
pendown()
begin_fill()
circle(5)
end_fill()

penup()
goto(10,-5)
pendown()
begin_fill()
circle(5)
end_fill()

#left eye
penup()
goto(-30,30)
pendown()
begin_fill()
circle(8)
end_fill()


#right eye
penup()
goto(30,30)
pendown()
begin_fill()
circle(8)
end_fill()

done()