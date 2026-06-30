import pgzrun
import random

WIDTH = 600
HEIGHT = 600

def draw():
    screen.clear()

    colors = ["red", "yellow", "green", "blue"]
    radius = 30

    for i in range(20):
        color = random.choice(colors)
        screen.draw.circle((300, 300), radius, color)
        radius += 20

pgzrun.go()