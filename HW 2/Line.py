import pgzrun
from random import randint

WIDTH = 300
HEIGHT = 300

def draw():
    r = 255
    g = 0
    b = randint(120, 255)
    x = 10
    y = 10
    for i in range(21):
        screen.draw.line((x, 10), (x, 290), (r, g, b))
        screen.draw.line((10, y), (290, y), (r, g, b))
        x += 14 
        y += 14      
        r -= 10
        g += 10
    
pgzrun.go()