import turtle
import math
import random
import time

# Screen setup
wn = turtle.Screen()
wn.title("Space Invaders")
wn.bgcolor("black")
wn.setup(width=800, height=800)
wn.tracer(0)

# Draw border
border_pen = turtle.Turtle()
border_pen.speed(0)
border_pen.color("white")
border_pen.penup()
border_pen.goto(-300, 300)
border_pen.pendown()
border_pen.pensize(3)
for side in range(4):
    border_pen.forward(600)
    border_pen.right(90)
border_pen.hideturtle()

# Score
score = 0
score_pen = turtle.Turtle()
score_pen.speed(0)
score_pen.color("white")
score_pen.penup()
score_pen.hideturtle()
score_pen.goto(-290, 310)
score_pen.write(f"Score: {score}", align="left", font=("Courier", 18, "normal"))

# Player
player = turtle.Turtle()
player.color("blue")
player.shape("triangle")
player.penup()
player.speed(0)
player.goto(0, -250)
player.setheading(90)
player_speed = 20

# Player movement
def move_left():
    x = player.xcor()
    x -= player_speed
    if x < -280:
        x = -280
    player.setx(x)

def move_right():
    x = player.xcor()
    x += player_speed
    if x > 280:
        x = 280
    player.setx(x)

# Aliens
number_of_aliens = 6
aliens = []

for i in range(number_of_aliens):
    alien = turtle.Turtle()
    alien.color("red")
    alien.shape("circle")
    alien.penup()
    alien.speed(0)
    x = -200 + (i * 80)
    y = 250
    alien.goto(x, y)
    aliens.append(alien)

alien_speed = 2

# Bullet
bullet = turtle.Turtle()
bullet.color("yellow")
bullet.shape("triangle")
bullet.penup()
bullet.speed(0)
bullet.setheading(90)
bullet.shapesize(0.5, 0.5)
bullet.hideturtle()

bullet_speed = 25
bullet_state = "ready"

# Fire bullet function
def fire_bullet():
    global bullet_state
    if bullet_state == "ready":
        bullet_state = "fire"
        x = player.xcor()
        y = player.ycor() + 10
        bullet.goto(x, y)
        bullet.showturtle()

# Collision check
def is_collision(t1, t2):
    distance = math.sqrt((t1.xcor() - t2.xcor())**2 + (t1.ycor() - t2.ycor())**2)
    return distance < 20

# Key bindings
wn.listen()
wn.onkeypress(move_left, "Left")
wn.onkeypress(move_right, "Right")
wn.onkeypress(fire_bullet, "space")

# Game Loop
game_over = False

while not game_over:
    wn.update()
    time.sleep(0.02) 

    for alien in aliens:
        x = alien.xcor()
        x += alien_speed
        alien.setx(x)

        # Border detection
        if alien.xcor() > 280 or alien.xcor() < -280:
            for a in aliens:
                a.sety(a.ycor() - 40)
            alien_speed *= -1


        if alien.ycor() < -240:
            game_over = True

        # Collision with bullet
        if bullet_state == "fire" and is_collision(bullet, alien):
            bullet.hideturtle()
            bullet_state = "ready"
            bullet.goto(0, -400)
            alien.goto(random.randint(-200, 200), 250)

            score += 10
            score_pen.clear()
            score_pen.write(f"Score: {score}", align="left", font=("Courier", 18, "normal"))

    # Bullet movement
    if bullet_state == "fire":
        y = bullet.ycor()
        y += bullet_speed
        bullet.sety(y)
        if bullet.ycor() > 300:
            bullet.hideturtle()
            bullet_state = "ready"

# GAME OVER screen
score_pen.goto(0, 0)
score_pen.write("GAME OVER", align="center", font=("Courier", 36, "normal"))
wn.update()

wn.mainloop()
