import numpy as np
import pygame as pg
from Colored_Triangle import Colored_Triangle, Colored_Cell

pg.init()
width = 600; height = 600
rows = 10; cols = 10
running = True
screen = pg.display.set_mode((width, height))
clock = pg.time.Clock()

pg.display.set_caption("Colored_Triangle_Simulator")

triangle = Colored_Triangle(width, height, rows, cols)
cells = triangle.create_cells()
print(cells[0])
max_distance = height / (2 * rows)

while running:
    for event in pg.event.get():
        if event.type == pg.MOUSEBUTTONDOWN:
            x, y = event.pos
            for i in range(cols, len(cells)):
                if cells[i].contains_point(x, y):
                    c_l = cells[i - cols + cells[i].row - 2].cell_color
                    c_r = cells[i - cols + cells[i].row - 1].cell_color
                    cells[i].change_color(c_l, c_r)
        if event.type == pg.QUIT:
            running = False
    screen.fill("white")
    triangle.draw(screen)
    pg.display.flip()
    clock.tick(60)

pg.quit()

    