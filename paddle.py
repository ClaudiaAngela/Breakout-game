from turtle import Turtle


class Paddle(Turtle):
    def __init__(self,position):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.shapesize(stretch_wid=1, stretch_len=5)
        self.penup()
        self.goto(position)
        # Stările de mișcare (la început paddle-ul stă pe loc)
        self.move_left = False
        self.move_right = False
        self.step = 20  # câți pixeli se mișcă la fiecare cadru

    # 1. Metodele apelate când APESI tastele

    def start_left(self):
        self.move_left = True

    def start_right(self):
        self.move_right = True

    # 2. Metodele apelate când ELIBEREZI tastele

    def stop_left(self):
        self.move_left = False

    def stop_right(self):
        self.move_right = False

    # 3. Metoda apelată în bucla while din main.py, la fiecare cadru

    def update_position(self):
        new_x = self.xcor()

        if self.move_left:
            new_x -= self.step
            if new_x < -350:
                new_x = -350

        if self.move_right:
            new_x += self.step
            if new_x > 350:
                new_x = 350

        # Mutăm pe new_x, iar y rămâne cel curent (self.ycor())
        self.goto(new_x, self.ycor())
