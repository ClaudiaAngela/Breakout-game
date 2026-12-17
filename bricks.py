import random
from turtle import Turtle
COLORS = ["red", "orange", "green", "yellow"]

class Brick(Turtle):
    def __init__(self,position,color):
        super().__init__()
        self.shape("square")
        self.color(color)
        self.shapesize(stretch_wid=1, stretch_len=3)
        self.penup()
        self.goto(position)