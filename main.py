"""
This Python exercise is inspired by the Hirst Painting.

Features:
- Uses an external library (colorgram) to extract colors from an image
- Uses the turtle module for drawing
- Uses random color selection
- Uses functions to pass and return values
- Uses a list to store extracted color data
"""


import colorgram
import turtle as turtle_module
import random

turtle_module.colormode(255)
GRID = 12
GAP = 50
DOT = 20
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 600
MARGIN = 20

# Apply margin to make sure the painting stays centered.
START_X = -SCREEN_WIDTH / 2 + MARGIN
START_Y = -SCREEN_HEIGHT / 2 + MARGIN

def start_painting(t, colors, x, y):
    t.setpos(x, y)

    for _ in range(GRID):
        for _ in range(GRID):
            t.color(random.choice(colors))
            t.dot(DOT)
            t.forward(GAP)

        y += GAP
        t.setpos(x, y)

def get_colors():
    # Color List
    colors = []

    # Color extraction
    extracted_colors = colorgram.extract('image.jpg', 20)

    # Loop to save the extracted color to new color list
    for color in extracted_colors:
        r = color.rgb.r
        g = color.rgb.g
        b = color.rgb.b
        new_color = (r, g, b)
        colors.append(new_color)

    return colors


def main():
    screen = turtle_module.Screen()
    screen.title("Hirst Painting in Python")
    screen.setup(SCREEN_WIDTH, SCREEN_HEIGHT)

    t = turtle_module.Turtle()
    t.penup()
    t.hideturtle()
    t.speed("fastest")

    list_of_colors = get_colors()
    start_painting(t, list_of_colors,START_X ,START_Y)

    screen.exitonclick()

if __name__ == "__main__":
    main()

