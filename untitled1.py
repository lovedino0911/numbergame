# -*- coding: utf-8 -*-
"""
Created on Sat Sep  6 12:55:58 2025

@author: user
"""

import turtle 
import random

ball_size = 20
player_size = 20

# objects

wn = turtle.Screen()
wn.setup(600, 600)
wn.title("Number Game by @lovedino")
wn.bgcolor("white")

player = turtle.Turtle()
player.shape("square")
player.color("blue")
player.penup()
player.goto(0, 0)

number = turtle.textinput("정수 입력", "정수 입력 : ")
balls = []
location = []

for digit in number :
    ball = turtle.Turtle()
    ball.shape("circle")
    ball.shapesize(ball_size/20)
    ball.color("white")
    ball.pencolor("black")
    ball.penup()
    
    
    for _ in range(100):
        x = random.randint(-250, 250)
        y = random.randint(-250, 250)
        if all(abs(x - lx) > ball_size*2 and abs(y - ly) > ball_size*2 for lx, ly in location):
            break
    
    ball.goto(x, y)
    
    #숫자 표시
     
    label = turtle.Turtle()
    label.hideturtle()
    label.penup()
    label.goto(x, y - 8)
    label.write(digit, align="center", font=("Arial", 14, "bold"))
    
    #숫자 가리기
    
    cover = turtle.Turtle
    cover.hideturtle()
    cover.color("white")
    cover.penup()
    cover.goto(x - 10, y - 10)
    cover.begin_fill()
    for _ in range(2):
        cover.forward(20)
        cover.left(90)
        cover.forward(10)
        cover.left(90)
    cover.end_fill()
    
    balls.append((ball, digit, label, cover))
    location.append((x, y))
    
# functions

def go_up():
    player.sety(player.ycor() + 20)

def go_down():
    player.sety(player.ycor() - 20)

def go_left():
    player.setx(player.xcor() - 20)

def go_right():
    player.setx(player.xcor() + 20)

number_index = 0

def game_loop():
    global number_index
    wn.update()
    if number_index < len(balls) :
        ball, digit = balls[number_index]
        if player.distance(ball) < ball_size :
            cover.clear()
            label.clear()
            ball.hideturtle()
            number_index += 1
        wn.ontimer(game_loop, 50)
    else : 
        pen = turtle.Turtle()
        pen.hideturtle()
        pen.penup()
        pen.goto(0, 0)
        pen.write(f"{number}", align = "center", font = ("Arial", 40, "bold"))

wn.listen()
wn.onkeypress(go_up, "w")
wn.onkeypress(go_down, "s")
wn.onkeypress(go_left, "a")
wn.onkeypress(go_right, "d")

game_loop()
wn.mainloop()
    