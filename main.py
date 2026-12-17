from turtle import Turtle, Screen
from paddle import Paddle
from ball import Ball
import time
from scoreboard import Scoreboard
from bricks import Brick,COLORS
screen = Screen()
screen.bgcolor("black")
screen.setup(width=800, height=600)
screen.title("Breakout")
screen.tracer(0)

paddle=Paddle((0,-250))

ball=Ball()
scoreboard=Scoreboard()


screen.listen()
screen.onkeypress(paddle.start_left, "Left")  #când apeși tasta
screen.onkeyrelease(paddle.stop_left, "Left")  #când eliberezi tasta.
screen.onkeypress(paddle.start_right, "Right")
screen.onkeyrelease(paddle.stop_right, "Right")

#Create bricks grid
bricks = []

for i in range(-360, 370, 65):
    for j in range(280, 100, -25):
        row_index = (280 - j) // 25  # 0..7 de sus în jos
        bricks.append(Brick((i,j),COLORS[(row_index // 2) % len(COLORS)]))



game_is_on=True
while game_is_on:
    time.sleep(ball.move_speed)
    paddle.update_position()
    screen.update()
    ball.move()

    #Detect collision with wall
    if ball.ycor() > 280:
        #needs to bounce
        ball.bounce_y()
    if ball.xcor() > 380 or ball.xcor() < -380:
        #needs to bounce
        ball.bounce_x()

    # detect collision w paddle
    if ball.distance(paddle) < 50 and ball.ycor()<=-230:
        ball.bounce_y()

    # Detect collision w bricks
    for brick in bricks:
        if ball.distance(brick) < 30:
            ball.bounce_y()
            brick.hideturtle()
            bricks.remove(brick)
            scoreboard.score_points(brick.fillcolor())


    #Detect paddle misses
    if ball.ycor() < - 290 :
       ball.reset_position()
       scoreboard.lose_lives()
screen.exitonclick()
