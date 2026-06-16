import pgzrun
import random

WIDTH = 600
HEIGHT = 600
number = 300

def draw():
    global number
    colors = ["red", "yellow", "green", "blue"]
    for i in range(20):
        color = random.choice(colors)
        rectangle = Rect((300,300),(number,number))
        rectangle.center = (300,300)
        screen.draw.rect((rectangle),(color))
        number -= 10


pgzrun.go()

