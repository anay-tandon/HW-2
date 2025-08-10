import pgzrun
from random import randint

WIDTH = 350
HEIGHT = 350

def draw():
    r = 255
    g = 50
    b = randint(120, 255) 
    radius = 150

    for i in range(20):
        screen.draw.circle((175, 175), radius, (r, g, b))
        radius -= 5
        r -= 10
        g += 5

pgzrun.go()

    
    