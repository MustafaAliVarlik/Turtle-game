import random
from random import randint
import turtle
import time

game_board = turtle.Screen()
game_board.bgcolor("lightblue4")
game_board.title("Turtle Game")
FONT = ('Arila',30,'normal')
score = 0

game_over  = False

gamer1_instance = turtle.Turtle()
gamer1_instance.shape('turtle')
gamer1_instance.shapesize(3,3,6)
gamer1_instance.speed(1)

turtle_list = [gamer1_instance]

countdown_turtle = turtle.Turtle()

#score
score_turtle = turtle.Turtle()
def turtle_score():
    score_turtle.color("green")
    score_turtle.speed('fast')

    top_height = game_board.window_height()
    y = top_height * 0.45

    score_turtle.penup()
    score_turtle.setpos(0,y)
    score_turtle.write("score: 0 ",align='center',font=(FONT))
    score_turtle.hideturtle()

def hide_turtle():
    gamer1_instance.hideturtle()
def game_start():
    if not game_over:
        hide_turtle()
        gamer1_instance.penup()
        gamer1_instance.goto(randint(-200,200),randint(-200,200))
        gamer1_instance.showturtle()
        game_board.ontimer(game_start, 400)

def countown(time):
    global game_over
    countdown_turtle.color("Black")
    countdown_turtle.speed('fast')

    top_height = game_board.window_height()
    y = top_height * 0.35
    countdown_turtle.penup()
    countdown_turtle.setpos(0, y)
    countdown_turtle.clear()
    if time > 0:
        countdown_turtle.clear()
        countdown_turtle.write(arg=f"Time: {time} ", align='center', font=(FONT))
        countdown_turtle.hideturtle()
        game_board.ontimer(lambda : countown(time - 1),1000)
    else:
        countdown_turtle.clear()
        countdown_turtle.write(arg="!Game Over!", align='center', font=(FONT))
        score_turtle.clear()
        score_turtle.write(f"Total Score: {score}", align='center', font=(FONT))
        game_over = True


turtle.tracer(0)
turtle_score()
countown(10)
turtle.tracer(1)

def click_turtle(x, y):
    if not game_over:
        global  score
        score += 1
        score_turtle.clear()
        score_turtle.write(f"score: {score}", align='center', font=(FONT))
        print(x, y,"+1 Point")
    else:
        print("Total Score:",score)
        pass

game_start()
gamer1_instance.onclick(click_turtle)

turtle.mainloop()
