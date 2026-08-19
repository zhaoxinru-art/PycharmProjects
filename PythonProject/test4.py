import turtle
import random

def draw_star(x, y):
    turtle.penup()
    turtle.goto(x, y)
    turtle.pendown()
    turtle.color("white")
    turtle.begin_fill()
    for _ in range(5):
        turtle.forward(10)
        turtle.right(144)
    turtle.end_fill()

def blink_star():
    stars = []
    for _ in range(50):
        x = random.randint(-300, 300)
        y = random.randint(-300, 300)
        draw_star(x, y)
        stars.append((x, y))
    return stars

def main():
    turtle.setup(800, 800)
    turtle.bgcolor("black")
    stars = blink_star()
    while True:
        for star in stars:
            turtle.penup()
            turtle.goto(star[0], star[1])
            turtle.pendown()
            if random.random() > 0.5:
                turtle.color("black")
                turtle.begin_fill()
                for _ in range(5):
                    turtle.forward(10)
                    turtle.right(144)
                turtle.end_fill()
            else:
                turtle.color("white")
                turtle.begin_fill()
                for _ in range(5):
                    turtle.forward(10)
                    turtle.right(144)
                turtle.end_fill()
        turtle.update()

if __name__ == "__main__":
    main()
