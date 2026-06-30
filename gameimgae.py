import pgzrun

WIDTH = 600
HIGHT = 600

actor = Actor("image")
actor.pos = 300,300
def draw():
    actor.draw()

pgzrun.go()