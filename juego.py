import turtle as tt
import time as t

Screen = tt.Screen()
Screen.title("Pong Game")
Screen.bgcolor("black")
x = 800
y = 600
Screen.setup(width=x, height=y)
Screen.screensize(x-2, y-2)

ball = tt.Turtle()
ball.shape("circle")
ball.shapesize(stretch_wid=1, stretch_len=1)
ball.color("white")
ball.speed(9)
ball.penup()
ball.setposition(0, 0)

barra1 = tt.Turtle()
barra1.shape("square")
barra1.shapesize(stretch_wid=6, stretch_len=1)
barra1.color("white")
barra1.speed(0)
barra1.penup()
barra1.setposition(-x/2 + 50, 0)

barra2 = tt.Turtle()
barra2.shape("square")
barra2.shapesize(stretch_wid=6, stretch_len=1)
barra2.color("white")
barra2.speed(0)
barra2.penup()
barra2.setposition(x/2 - 50, 0)


Timer = tt.Turtle()
Timer.color("white")
Timer.shapesize(1)
Timer.hideturtle()
Timer.penup()
limitesuperior = y/2 - 1
limiteinferior = -y/2 + 1
limitederecho = x/2 - 1
limiteizquierdo = -x/2 + 1

for _ in range(3):
    Timer.clear()
    Timer.setposition(0, 250)
    Timer.write("Starting in " + str(3 - _), align="center", font=("Arial", 24, "normal"))
    print("Starting in", 3 - _)
    t.sleep(1)

Timer.clear()

def move_up(paddle):
    paddle.sety(min(paddle.ycor() + 50, limitesuperior))
def move_down(paddle):
    paddle.sety(max(paddle.ycor() - 50, limiteinferior))

Screen.onkeypress(lambda: move_up(barra1), "w")
Screen.onkeypress(lambda: move_down(barra1), "s")
Screen.onkeypress(lambda: move_up(barra2), "Up")
Screen.onkeypress(lambda: move_down(barra2), "Down")

Screen.listen()
ball.setheading(45)
jugando = True
angulo = ball.heading()
Screen.tracer(0)
while jugando:
    ball.forward(0.4)

    if ball.ycor() >= limitesuperior or ball.ycor() <= limiteinferior:
            angulo = ball.heading()
            ball.setheading(360 - angulo)
            print("Ball hit the wall")
    if ball.xcor() >= (barra2.xcor() - 10) or ball.xcor() <= (barra1.xcor() + 10):
        angulo = ball.heading()
        ball.setheading((180 - angulo) % 360)
        print("Ball hit the wall")
    if ball.xcor() >= limitederecho or ball.xcor() <= limiteizquierdo:
        ball.setposition(0, 0)
        ball.setheading(45)
        t.sleep(1)
        angulo = ball.heading()
    

    Screen.update()





