import numpy as np
import pygame as pg
from Colored_Triangle import Colored_Triangle, Colored_Cell

pg.init()
width = 600; height = 600
running = True
screen = pg.display.set_mode((width, height))
clock = pg.time.Clock()

pg.display.set_caption("Colored_Triangle_Simulator")

triangle = Colored_Triangle(width, height, 11, 11)
triangle.create_cells()

while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
    screen.fill("white")
    triangle.draw(screen)
    pg.display.flip()
    clock.tick(60)

pg.quit()

    