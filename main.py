import turtle as t
import time as m
import carman as c
import player as p
score=0
wr=t.Turtle()
wr.hideturtle()
wr.penup()
wr.color("black")
speed1=10
lastscore=score
screen = t.Screen()
screen.setup(width=600, height=600)
screen.tracer(0)
car=c.Carman()
tur=p.Player()
screen.listen()
screen.onkeypress(tur.move1,"w")
carlist=[]
for i in range(0,20):
    carlist.append(c.Carman())

game_is_on = True
while game_is_on:
    m.sleep(0.1)
    screen.update()
    
    for i in range (0,20):
        carlist[i].move(speed1)
        if tur.distance(carlist[i])<20:
            wr.write(f"game over",align="center",font=("Courier",50,"bold"))
            game_is_on=False
        if tur.distance((0,300))<20:
            speed1+=5
            tur.reset1()
            
        if carlist[i].distance((-600,0))<300:
            carlist[i].resetpos1()
screen.exitonclick()