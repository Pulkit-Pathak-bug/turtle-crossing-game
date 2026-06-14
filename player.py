import turtle as t
class Player(t.Turtle):
    def __init__(self):
        super().__init__()
        self.shape("turtle")
        self.penup()
        self.goto(0,-280)
        self.setheading(90)
    def move1(self):
        self.goto(self.xcor(),self.ycor()+10)
    def reset1(self):
        self.goto(0,-280)