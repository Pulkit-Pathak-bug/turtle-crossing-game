import turtle as t
import random as r
import time as m
class Carman(t.Turtle):
    def __init__(self):
        super().__init__()
        self.colours=["red","green","blue","yellow","orange","purple","magenta","cyan"]
        self.color(r.choice(self.colours))
        self.shape("square")
        self.shapesize(1,4)
        self.penup()
        self.goto(r.randint(310,900),r.randint(-260,280))
    def move(self,speed1):
        self.goto(self.xcor()-speed1,self.ycor())

    def resetpos1(self):
        self.goto(r.randint(350,400),r.randint(-260,280))