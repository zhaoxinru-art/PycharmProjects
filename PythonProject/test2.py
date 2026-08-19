import turtle

def draw_colorful_spiral():
    colors = ["red", "orange", "yellow", "green", "blue", "indigo", "violet"]
    turtle.speed(0)
    turtle.bgcolor("black")

    for i in range(180):
        turtle.pencolor(colors[i % len(colors)])
        turtle.forward(i * 2)
        turtle.left(90)

    turtle.hideturtle()
    turtle.done()

if __name__ == "__main__":
    draw_colorful_spiral()
