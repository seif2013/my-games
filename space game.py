import random
import turtle

from pygame.draw import circle

# Setup the turtle screen
turtle.speed(0)
turtle.bgcolor('black')
turtle.ht()
turtle.setundobuffer(1)
turtle.tracer(0)

turtle.title("Space Invaders")
turtle.pencolor('white')


# Define a custom Sprite class
class Sprite(turtle.Turtle):
    def __init__(self, spriteshape, color, startx, starty):
        super().__init__(shape=spriteshape)
        self.speed(0)
        self.penup()
        self.color(color)
        self.goto(startx, starty)
        self.move_speed = 5

    def move(self):
        self.forward(self.move_speed)
        if self.xcor() > 290:
            self.setx(290)
            self.right(60)
        if self.xcor() < -290:
            self.setx(-290)
            self.right(60)
        if self.ycor() > 290:
            self.sety(290)
            self.right(60)
        if self.ycor() < -290:
            self.sety(-290)
            self.right(60)

    def is_collision(self, other):
        return self.distance(other) < 20


class Player(Sprite):
    def __init__(self, spriteshape, color, startx, starty):
        super().__init__(spriteshape, color, startx, starty)
        self.move_speed = 8
        self.lives = 3

    def turn_left(self):
        self.left(45)

    def turn_right(self):
        self.right(45)

    def accelerate(self):
        self.move_speed += 1

    def decelerate(self):
        self.move_speed -= 1


class Enemy(Sprite):
    def __init__(self, spriteshape, color, startx, starty):
        super().__init__(spriteshape, color, startx, starty)
        self.move_speed = 6
        self.setheading(random.randint(0, 360))


class Ally(Sprite):
    def __init__(self, spriteshape, color, startx, starty):
        super().__init__(spriteshape, color, startx, starty)
        self.move_speed = 8
        self.setheading(random.randint(0, 360))

    def move(self):
        self.forward(self.move_speed)
        if self.xcor() > 290:
            self.setx(290)
            self.left(60)
        if self.xcor() < -290:
            self.setx(-290)
            self.left(60)
        if self.ycor() > 290:
            self.sety(290)
            self.left(60)
        if self.ycor() < -290:
            self.sety(-290)
            self.left(60)


class Missile(Sprite):
    def __init__(self, spriteshape, color, startx, starty):
        super().__init__(spriteshape, color, startx, starty)
        self.shapesize(stretch_wid=0.3, stretch_len=0.4)
        self.speed = 25
        self.status = 'ready'
        self.goto(-1000, 1000)

    def fire(self):
        if self.status == 'ready':
            self.goto(player.xcor(), player.ycor())
            self.setheading(player.heading())
            self.status = 'firing'

    def move(self):
        if self.status == 'firing':
            self.forward(self.speed)
            if (self.xcor() > 290 or self.xcor() < -290 or
                    self.ycor() > 290 or self.ycor() < -290):
                self.goto(-1000, 1000)
                self.status = 'ready'

class particle (Sprite):
    def __init__(self, spriteshape, color, startx, starty):
        super().__init__(spriteshape, color, startx, starty)
        self.shapesize(stretch_wid=0.1, stretch_len=0.1)
        self. goto(-1000, -1000)
        self.frame = 0

    def explode(self, startx, starty):
        self. goto(startx, starty)
        self.setheading(random.randint(0, 360))
    def move(self):
        self.fd(10)

class Game:
    def __init__(self):
        self.score = 0
        self.pen = turtle.Turtle()
        self.pen.hideturtle()
        self.pen.speed(0)
        self.pen.color('white')
        self.pen.pensize(3)
        self.draw_border()
        self.show_status()

    def draw_border(self):
        self.pen.penup()
        self.pen.goto(-300, 300)
        self.pen.pendown()
        for _ in range(4):
            self.pen.forward(600)
            self.pen.right(90)
        self.pen.penup()

    def show_status(self):
        self.pen.undo()
        msg = 'score: %s' % self.score
        self.pen.penup()
        self.pen.goto(-300, 310)  # Score above border
        self.pen.write(msg, font=('Arial', 16, 'normal'))


# Initialize game and sprites
game = Game()
player = Player('triangle', 'white', 0, 0)
enemy = Enemy('circle', 'red', -100, 0)
missile = Missile('triangle', 'yellow', 0, 0)
ally = Ally('square', 'blue', 0, 0)

# Bind controls
turtle.onkey(player.turn_left, 'Left')
turtle.onkey(player.turn_right, 'Right')
turtle.onkey(player.accelerate, 'Up')
turtle.onkey(player.decelerate, 'Down')
turtle.onkey(missile.fire, 'space')
turtle.listen()


# Game loop — no score increase, collisions still work
def game_loop():
    player.move()
    enemy.move()
    missile.move()
    ally.move()

    # Player hits enemy
    if player.is_collision(enemy):
        enemy.goto(random.randint(-250, 250), random.randint(-250, 250))
        enemy.setheading(random.randint(0, 360))
        game.score -= 100
        game.show_status()
        for particle in particles:
            particle.goto(missile.xcor(), missile.ycor())

    # Missile hits enemy
    if missile.is_collision(enemy):
        enemy.goto(random.randint(-250, 250), random.randint(-250, 250))
        enemy.setheading(random.randint(0, 360))
        missile.goto(-1000, 1000)
        missile.status = 'ready'
        game.score += 100
        game.show_status()

    # Missile hits ally
    if missile.is_collision(ally):
        ally.goto(random.randint(-250, 250), random.randint(-250, 250))
        ally.setheading(random.randint(0, 360))
        missile.goto(-1000, 1000)
        missile.status = 'ready'
        game.score -= 50
        game.show_status()

    turtle.update()
    turtle.ontimer(game_loop, 16)  # ~60 FPS


# Start game
game_loop()
turtle.mainloop()
import random
import turtle

# Setup the turtle screen
turtle.speed(0)
turtle.bgcolor('black')
turtle.ht()
turtle.setundobuffer(1)
turtle.tracer(0)  # Manual screen updates for performance

# Define a custom Sprite class
class Sprite(turtle.Turtle):
    def __init__(self, spriteshape, color, startx, starty):
        super().__init__(shape=spriteshape)
        self.speed(0)
        self.penup()
        self.color(color)
        self.goto(startx, starty)
        self.move_speed = 5

    def move(self):
        self.forward(self.move_speed)
        if self.xcor() > 290:
            self.setx(290)
            self.right(60)
        if self.xcor() < -290:
            self.setx(-290)
            self.right(60)
        if self.ycor() > 290:
            self.sety(290)
            self.right(60)
        if self.ycor() < -290:
            self.sety(-290)
            self.right(60)

    def is_collision(self, other):
        return self.distance(other) < 20


class Player(Sprite):
    def __init__(self, spriteshape, color, startx, starty):
        super().__init__(spriteshape, color, startx, starty)
        self.move_speed = 8
        self.lives = 3

    def turn_left(self):
        self.left(45)

    def turn_right(self):
        self.right(45)

    def accelerate(self):
        self.move_speed += 1

    def decelerate(self):
        self.move_speed -= 1


class Enemy(Sprite):
    def __init__(self, spriteshape, color, startx, starty):
        super().__init__(spriteshape, color, startx, starty)
        self.move_speed = 6
        self.setheading(random.randint(0, 360))


class Ally(Sprite):
    def __init__(self, spriteshape, color, startx, starty):
        super().__init__(spriteshape, color, startx, starty)
        self.move_speed = 8
        self.setheading(random.randint(0, 360))

    def move(self):
        self.forward(self.move_speed)
        if self.xcor() > 290:
            self.setx(290)
            self.left(60)
        if self.xcor() < -290:
            self.setx(-290)
            self.left(60)
        if self.ycor() > 290:
            self.sety(290)
            self.left(60)
        if self.ycor() < -290:
            self.sety(-290)
            self.left(60)


class Missile(Sprite):
    def __init__(self, spriteshape, color, startx, starty):
        super().__init__(spriteshape, color, startx, starty)
        self.shapesize(stretch_wid=0.3, stretch_len=0.4)
        self.speed = 25
        self.status = 'ready'
        self.goto(-1000, 1000)

    def fire(self):
        if self.status == 'ready':
            self.goto(player.xcor(), player.ycor())
            self.setheading(player.heading())
            self.status = 'firing'

    def move(self):
        if self.status == 'firing':
            self.forward(self.speed)
            if (self.xcor() > 290 or self.xcor() < -290 or
                self.ycor() > 290 or self.ycor() < -290):
                self.goto(-1000, 1000)
                self.status = 'ready'


# Game class with ONLY border + static score
class Game:
    def __init__(self):
        self.score = 0
        self.pen = turtle.Turtle()
        self.pen.hideturtle()
        self.pen.speed(0)
        self.pen.color('white')
        self.pen.pensize(3)
        self.draw_border()
        self.show_status()

    def draw_border(self):
        self.pen.penup()
        self.pen.goto(-300, 300)
        self.pen.pendown()
        for _ in range(4):
            self.pen.forward(600)
            self.pen.right(90)
        self.pen.penup()

    def show_status(self):
        self.pen.undo()
        msg = 'score: %s' % self.score
        self.pen.penup()
        self.pen.goto(-300, 310)  # Score above border
        self.pen.write(msg, font=('Arial', 16, 'normal'))


# Initialize game and sprites
game = Game()
player = Player('triangle', 'white', 0, 0)
enemy = Enemy('circle', 'red', -100, 0)
missile = Missile('triangle', 'yellow', 0, 0)
ally = Ally('square', 'blue', 0, 0)

enemies = []
for i in range(6):
    enemies.append(Enemy("circle", "red", -100, 0))

allies = []
for i in range(6):
    allies.append(Ally("circle", "red", -100, 0))

for i in range(20):
    particle.append(particle('circle' , 'orange', 0, 0))

# Bind controls
turtle.onkey(player.turn_left, 'Left')
turtle.onkey(player.turn_right, 'Right')
turtle.onkey(player.accelerate, 'Up')
turtle.onkey(player.decelerate, 'Down')
turtle.onkey(missile.fire, 'space')
turtle.listen()


# Game loop — no score increase, collisions still work
while True:
    player.move()
    missile.move()

    for enemy in enemies:
        enemy.move()

    for ally in allies:
        ally.move()

    # Player hits enemy
    if player.is_collision(enemy):
        enemy.goto(random.randint(-250, 250), random.randint(-250, 250))
        enemy.setheading(random.randint(0, 360))
        game.score -= 100
        game.show_status()

    # Missile hits enemy
    if missile.is_collision(enemy):
        enemy.goto(random.randint(-250, 250), random.randint(-250, 250))
        enemy.setheading(random.randint(0, 360))
        missile.goto(-1000, 1000)
        missile.status = 'ready'
        game.score += 100
        game.show_status()

    # Missile hits ally
    if missile.is_collision(ally):
        ally.goto(random.randint(-250, 250), random.randint(-250, 250))
        ally.setheading(random.randint(0, 360))
        missile.goto(-1000, 1000)
        missile.status = 'ready'
        game.score -= 50
        game.show_status()

    turtle.update()
    turtle.ontimer(game_loop, 16)  # ~60 FPS


# Start game
game_loop()
turtle.mainloop()
