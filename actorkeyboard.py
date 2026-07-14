import pgzrun
import random
import time

WIDTH = 600
HEIGHT = 600

score = 0

actor = Actor("imagebee")
actor.pos = (300, 300)
gameoverr = False
flower = Actor("flower")
flower.pos = (100, 300)

def draw():
    screen.blit("grass", (0, 0))
    actor.draw()
    flower.draw()

    screen.draw.text(f"Score: {score}", (10, 10), fontsize=40, color="white")
    if gameoverr == True:
        screen.blit("grass", (0, 0))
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

    if actor.colliderect(flower):
        score += 1

        flower.x = random.randint(30, WIDTH - 30)
        flower.y = random.randint(30, HEIGHT - 30)

def gameover():
    global gameoverr
    gameoverr = True

clock.schedule(gameover,20)



pgzrun.go()