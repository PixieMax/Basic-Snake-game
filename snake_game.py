import turtle
import time
import random

# -----------------------------
# Game settings
# -----------------------------
delay = 0.1
score = 0
high_score = 0

# -----------------------------
# Screen
# -----------------------------
screen = turtle.Screen()
screen.title("Snake Game")
screen.bgcolor("black")
screen.setup(width=600, height=600)
screen.tracer(0)

# -----------------------------
# Snake head
# -----------------------------
head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("green")
head.penup()
head.goto(0, 0)
head.direction = "stop"

# -----------------------------
# Food
# -----------------------------
food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("red")
food.penup()
food.goto(100, 100)

# -----------------------------
# Snake body
# -----------------------------
segments = []

# -----------------------------
# Score display
# -----------------------------
text = turtle.Turtle()
text.speed(0)
text.color("white")
text.penup()
text.hideturtle()
text.goto(0, 260)
text.write(
    "Score: 0  High Score: 0",
    align="center",
    font=("Arial", 18, "normal")
)

# -----------------------------
# Movement functions
# -----------------------------
def go_up():
    if head.direction != "down":
        head.direction = "up"


def go_down():
    if head.direction != "up":
        head.direction = "down"


def go_left():
    if head.direction != "right":
        head.direction = "left"


def go_right():
    if head.direction != "left":
        head.direction = "right"


def move():
    if head.direction == "up":
        y = head.ycor()
        head.sety(y + 20)

    if head.direction == "down":
        y = head.ycor()
        head.sety(y - 20)

    if head.direction == "left":
        x = head.xcor()
        head.setx(x - 20)

    if head.direction == "right":
        x = head.xcor()
        head.setx(x + 20)


# -----------------------------
# Keyboard controls
# -----------------------------
screen.listen()

screen.onkeypress(go_up, "Up")
screen.onkeypress(go_down, "Down")
screen.onkeypress(go_left, "Left")
screen.onkeypress(go_right, "Right")

# Also allow WASD
screen.onkeypress(go_up, "w")
screen.onkeypress(go_down, "s")
screen.onkeypress(go_left, "a")
screen.onkeypress(go_right, "d")

# -----------------------------
# Main game loop
# -----------------------------
while True:

    screen.update()

    # -------------------------
    # Wall collision
    # -------------------------
    if (
        head.xcor() > 280
        or head.xcor() < -280
        or head.ycor() > 280
        or head.ycor() < -280
    ):
        time.sleep(1)

        head.goto(0, 0)
        head.direction = "stop"

        # Remove body
        for segment in segments:
            segment.goto(1000, 1000)

        segments.clear()

        score = 0

        text.clear()
        text.write(
            "Score: {}  High Score: {}".format(score, high_score),
            align="center",
            font=("Arial", 18, "normal")
        )

    # -------------------------
    # Food collision
    # -------------------------
    if head.distance(food) < 20:

        # Move food
        x = random.randint(-14, 14) * 20
        y = random.randint(-14, 14) * 20
        food.goto(x, y)

        # Add new snake segment
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("lightgreen")
        new_segment.penup()

        segments.append(new_segment)

        # Increase score
        score += 10

        if score > high_score:
            high_score = score

        text.clear()
        text.write(
            "Score: {}  High Score: {}".format(score, high_score),
            align="center",
            font=("Arial", 18, "normal")
        )

    # -------------------------
    # Move body
    # -------------------------
    for i in range(len(segments) - 1, 0, -1):
        x = segments[i - 1].xcor()
        y = segments[i - 1].ycor()
        segments[i].goto(x, y)

    # First segment follows head
    if len(segments) > 0:
        segments[0].goto(head.xcor(), head.ycor())

    # Move head
    move()

    # -------------------------
    # Self collision
    # -------------------------
    for segment in segments:
        if segment.distance(head) < 20:
            time.sleep(1)

            head.goto(0, 0)
            head.direction = "stop"

            for segment in segments:
                segment.goto(1000, 1000)

            segments.clear()

            score = 0

            text.clear()
            text.write(
                "Score: {}  High Score: {}".format(score, high_score),
                align="center",
                font=("Arial", 18, "normal")
            )

    time.sleep(delay)

screen.mainloop()

