import pgzrun
import random
WIDTH = 600
HEIGHT = 600

actor = Actor("imagebee")
actor.pos = 300,300
flower = Actor("flower")
flower.pos= 100,300
def draw():
    screen.blit("grass",(0,0))
    actor.draw()
    flower.draw()
def update():
    if keyboard.left:
        x = actor.x
        y = actor.y
        x -= 10
        actor.pos = x,y

    if keyboard.up:
        x = actor.x
        y = actor.y
        y -= 10
        actor.pos = x,y
    if keyboard.down:
        x = actor.x
        y = actor.y
        y += 10
        actor.pos = x,y
    if keyboard.right:
        x = actor.x
        y = actor.y
        x += 10
        actor.pos = x,y
    if actor.colliderect(flower):
        fx = random.randint(0,600)
        fy = random.randint(0,600)
        flower.pos = fx,fy
pgzrun.go()