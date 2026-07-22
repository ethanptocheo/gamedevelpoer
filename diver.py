import pgzrun
import random
import time

WIDTH = 600
HEIGHT = 600

score = 0

actor = Actor("diver")
actor.pos = (300, 300)
gameoverr = False
pearl = Actor("pearl")
pearl.pos = (100, 300)

def draw():
    screen.blit("sea", (0, 0))
    actor.draw()
    pearl.draw()

    screen.draw.text(f"Score: {score}", (10, 10), fontsize=40, color="white")
    if gameoverr == True:
        screen.blit("sea", (0, 0))
        screen.draw.text(f"gameover",(150,250), fontsize = 100)
        
def update():
    global score

    if keyboard.left:
        actor.x -= 10

    if keyboard.right:
        actor.x += 10

    if keyboard.up:
        actor.y -= 10

    if keyboard.down:
        actor.y += 10

    if actor.colliderect(pearl):
        score += 1

        pearl.x = random.randint(30, WIDTH - 30)
        pearl.y = random.randint(30, HEIGHT - 30)

def gameover():
    global gameoverr
    gameoverr = True

clock.schedule(gameover,20)



pgzrun.go()