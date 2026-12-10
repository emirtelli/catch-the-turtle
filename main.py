import turtle
import random

GAME_DURATION = 20
MOVE_INTERVAL = 700
WIN_SCORE = 5

screen = turtle.Screen()
screen.setup(600, 700)
screen.title("Catch the Turtle")
screen.bgcolor("cyan")

score = 0
remaining_time = GAME_DURATION
game_running = True

# Turtle
pen = turtle.Turtle()
pen.shape("turtle")
pen.color("green")
pen.shapesize(2, 2)
pen.penup()
pen.speed(0)

# Score display
score_text = turtle.Turtle()
score_text.hideturtle()
score_text.speed(0)
score_text.penup()
score_text.goto(0, 300)

# Timer display
time_text = turtle.Turtle()
time_text.hideturtle()
time_text.speed(0)
time_text.penup()
time_text.goto(0, 250)

# Restart button
button = turtle.Turtle()
button.hideturtle()
button.speed(0)
button.shape("square")
button.shapesize(2, 6)
button.color("green")
button.penup()

# Restart button text
button_text = turtle.Turtle()
button_text.hideturtle()
button_text.speed(0)
button_text.penup()
button_text.color("white")
button_text.goto(0, -12)


def move_turtle():
    if game_running:
        x = random.randint(-200, 200)
        y = random.randint(-200, 200)
        pen.goto(x, y)

    screen.ontimer(move_turtle, MOVE_INTERVAL)


def write_time(time):
    time_text.clear()
    time_text.write(
        f"Time: {time}",
        font=("Courier", 24, "normal"),
        align="center"
    )


def write_score(score):
    score_text.clear()
    score_text.write(
        f"Score: {score}",
        font=("Courier", 24, "normal"),
        align="center"
    )


def countdown():
    global remaining_time

    if game_running:
        remaining_time -= 1
        write_time(remaining_time)

        if remaining_time > 0:
            screen.ontimer(countdown, 1000)
        else:
            end_game()


def increase_score(x, y):
    global score

    if game_running:
        score += 1
        write_score(score)


def end_game():
    global game_running

    game_running = False

    pen.hideturtle()
    time_text.clear()

    button.showturtle()
    button_text.write(
        "Restart",
        align="center",
        font=("Courier", 16, "bold")
    )

    if score >= WIN_SCORE:
        message = "Winner!"
    else:
        message = "Game Over!"

    time_text.write(
        message,
        font=("Courier", 24, "normal"),
        align="center"
    )


def reset_game():
    global game_running, remaining_time, score

    remaining_time = GAME_DURATION
    score = 0
    game_running = True

    button.hideturtle()
    button_text.clear()

    write_time(remaining_time)
    write_score(score)

    pen.showturtle()

    screen.ontimer(countdown, 1000)


def button_clicked(x, y):
    if not game_running:
        if -60 <= x <= 60 and -20 <= y <= 20:
            reset_game()


# Initialize game
write_score(score)
write_time(remaining_time)

pen.onclick(increase_score)
screen.onclick(button_clicked)

move_turtle()
screen.ontimer(countdown, 1000)

screen.mainloop()
