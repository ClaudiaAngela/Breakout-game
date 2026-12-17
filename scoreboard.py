from turtle import Turtle


class Scoreboard(Turtle):

  def __init__(self):
    super().__init__()
    self.penup()
    self.color("white")
    self.hideturtle()
    self.life = 3
    self.points = 0
    self.update_scoreboard()

  def update_scoreboard(self):
    self.clear()
    self.goto(320, -230)
    self.write(f"Lives: {self.life}", align="center", font=("Arial", 20, "normal"))
    self.goto(320, -265)
    self.write(f"Score: {self.points}", align="center", font=("Arial", 20, "normal"))

  def score_points(self, brick_color):
    if brick_color == "yellow":
      self.points += 1
    elif brick_color == "green":
      self.points += 3
    elif brick_color == "orange":
      self.points += 5
    else:
      self.points += 7
    self.update_scoreboard()

  def lose_lives(self):
    self.life -= 1
    self.update_scoreboard()
    if self.life <= 0:
      self.game_over()

  def game_over(self):
    self.goto(0, 0)
    self.write("Game Over!", align="center", font=("Arial", 50, "normal"))