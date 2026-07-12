import pgzrun
import random
WIDTH = 600
HIGHT = 600
message = "you missed"
actor = Actor("image")
actor.pos = 300,300

def draw():
    screen.clear()
    actor.draw()
    screen.draw.text(message,(300,550))
def on_mouse_down(pos):
    if actor.collidepoint(pos):
        global message
        x = random.randint(10,590)
        y = random.randint(10,590)
        actor.pos = x,y
        message = "good shot"
    else:
        message = "you missed"
pgzrun.go()