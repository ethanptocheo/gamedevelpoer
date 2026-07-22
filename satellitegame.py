import pgzrun
import random
WIDTH = 600
HEIGHT = 600
lists = []
line = []
sat = 0
for i in range(8):
        sx = random.randint(10,580)
        sy = random.randint(10,580)
        s = Actor("satellite")
        s.pos = (sx,sy)
        lists.append(s)
        
def draw():
    number = 1
    screen.blit("space",(0,0))
    for index in lists:
         index.draw()
         ix = index.x
         iy = index.y
         screen.draw.text(f"{number}",(ix,iy))
         number += 1
    for ind in line:
         screen.draw.line(ind[0],ind[1],"white")
def on_mouse_down(pos):
    global line
    global sat
    if sat < 8:
         ss = lists[sat]

         if ss.collidepoint(pos):
              
              if sat > 0:
                   pre = lists[sat-1]
                   line.append((pre.pos,ss.pos))
              sat += 1


pgzrun.go()