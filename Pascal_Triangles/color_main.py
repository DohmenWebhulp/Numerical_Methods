import numpy as np
import pygame as pg

import pygame as pg
import numpy as np
import math 
from Honeycomb import Honeycomb
from Bee import Bee, HoneyBee, SolitaryBee
from Swarm import Swarm

pg.init()
width = 600; height = 600
running = True
screen = pg.display.set_mode((width, height))
clock = pg.time.Clock()

bee_image = pg.image.load("Bee_Hotel_Simulator/bee.png").convert_alpha()
rect = bee_image.get_bounding_rect()

bee_image = bee_image.subsurface(rect).copy()
bee_image = pg.transform.scale(bee_image, (15, 15))

pg.display.set_caption("Colored_Triangle_Simulator")

honeycomb = Honeycomb(width, height, 20, 20)
honeycomb.create_cells()

while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
    screen.fill("white")
    
    pg.display.flip()
    clock.tick(60)

pg.quit()

    