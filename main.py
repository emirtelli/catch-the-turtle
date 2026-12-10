import turtle
import random

screen = turtle.Screen()
screen.setup(600, 700)
screen.title("Catch the Turtle")
screen.bgcolor("cyan")

score = 0
remaining_time = 10
game_running = True

pen = turtle.Turtle()
pen.shape("turtle")
pen.color("green")
pen.shapesize(2, 2)
pen.penup()
pen.speed(0)

score_text = turtle.Turtle()
score_text.penup()
score_text.speed(0)
score_text.hideturtle()
score_text.goto(0, 300)

time_text = turtle.Turtle()
time_text.penup()
time_text.speed(0)
time_text.hideturtle()
time_text.goto(0, 250)


def move_turtle():
    if game_running:
        x = random.randint(-200, 200)
        y = random.randint(-200, 200)
        pen.goto(x, y)

        screen.ontimer(move_turtle, 700)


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

    if score >= 5:
        message = "Winner!"
    else:
        message = "Game Over!"

    time_text.write(
        message,
        font=("Courier", 24, "normal"),
        align="center"
    )


write_score(score)
write_time(remaining_time)

pen.onclick(increase_score)

move_turtle()
screen.ontimer(countdown, 1000)

screen.mainloop()