import pgzrun
import random
WIDTH = 600
HEIGHT = 600
lists = []
for i in range(8):
        sx = random.randint(10,580)
        sy = random.randint(10,580)
        s = Actor("satellite")
        s.pos = (sx,sy)
        lists.append(s)

def draw():
    screen.blit("space",(0,0))
    for index in lists:
         index.draw()

def on_mouse_down(pos):
    pass



pgzrun.go()