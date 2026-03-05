import turtle
import random
import time

# Ask the user how fast they want the snake (1 = slow, 10 = fast)
user_input = int(input("Enter snake speed (1 slow - 10 fast): "))
# Convert to delay (smaller number = faster snake)
speed = 0.2 - (user_input * 0.015)
if speed < 0.03:
    speed = 0.03

# Create variables to store score, high score, and snake body list
score = 0
high_score = 0
snake_body = []


# Set up the screen (title, color, size)
screen = turtle.Screen()
screen.bgcolor("light green")
screen.setup(width=600, height=600)
screen.tracer(0)
screen.addshape("apple.gif")

# Create the snake head at the center with direction set to stop
head = turtle.Turtle("square")
head.color("blue")
head.penup()
head.goto(0, 0)
head.direction = "stop"


# Create the apple and place it on the board
apple = turtle.Turtle("apple.gif")
apple.penup()
apple.goto(0, 100)


# Create the scoreboard and function to update score display
pen = turtle.Turtle()
pen.hideturtle()
pen.penup()
pen.color("white")
pen.goto(0, 260)


def update_scoreboard():
    pen.clear()
    pen.write("Score: {}  High Score: {}".format(score, high_score),
              align="center", font=("Courier", 24, "normal"))

update_scoreboard()


# Draw a thick square border using a loop that runs 4 times
border = turtle.Turtle()
border.pensize(20)
border.speed(0)
border.color("dark green")
border.penup()
border.goto(-200, 200)
border.pendown()

for _ in range(4):
    border.forward(400)
    border.right(90)


# Create movement functions that change direction but prevent reversing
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


# Create move function that moves the snake 20 pixels in its direction
def move():
    if head.direction == "up":
        head.sety(head.ycor() + 20)
    if head.direction == "down":
        head.sety(head.ycor() - 20)
    if head.direction == "left":
        head.setx(head.xcor() - 20)
    if head.direction == "right":
        head.setx(head.xcor() + 20)


# Create reset function to restart the game after losing
# Use a loop to remove all body pieces
def reset_game():
    global score
    time.sleep(1)
    head.goto(0, 0)
    head.direction = "stop"

    for piece in snake_body:
        piece.goto(1000, 1000)

    snake_body.clear()
    score = 0
    update_scoreboard()


# Set up keyboard controls
screen.listen()
screen.onkeypress(go_up, "w")
screen.onkeypress(go_down, "s")
screen.onkeypress(go_left, "a")
screen.onkeypress(go_right, "d")


# Start main game loop so the game runs continuously
while True:
    screen.update()

    # Check if snake hits the border
    if (
        head.xcor() > 190 or
        head.xcor() < -190 or
        head.ycor() > 190 or
        head.ycor() < -190
    ):
        reset_game()


    # Check if snake eats the apple
    # Use a loop to keep generating positions until it is not touching the snake
    if head.distance(apple) < 20:

        valid = False
        while not valid:
            x = random.randint(-180, 180)
            y = random.randint(-180, 180)
            apple.goto(x, y)

            valid = True

            if head.distance(apple) < 20:
                valid = False

            for piece in snake_body:
                if piece.distance(apple) < 20:
                    valid = False

        # Add a new body piece and update score
        new_piece = turtle.Turtle("square")
        new_piece.color("blue")
        new_piece.penup()
        snake_body.append(new_piece)

        score += 10
        if score > high_score:
            high_score = score

        update_scoreboard()


    # Move the snake body
    # Save the head position, move the head, then loop through body pieces
    old_x = head.xcor()
    old_y = head.ycor()

    move()

    for piece in snake_body:
        temp_x = piece.xcor()
        temp_y = piece.ycor()

        piece.goto(old_x, old_y)

        old_x = temp_x
        old_y = temp_y


    # Check for self collision using a loop
    for piece in snake_body:
        if piece.distance(head) < 20:
            reset_game()

    # Pause slightly to control speed
    time.sleep(speed)
