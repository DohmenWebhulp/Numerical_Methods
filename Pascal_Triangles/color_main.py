import numpy as np
import pygame as pg
from Colored_Triangle import Colored_Triangle, Colored_Cell

pg.init()
width = 600; height = 600
rows = 160; cols = 160
running = True
screen = pg.display.set_mode((width, height))
clock = pg.time.Clock()

pg.display.set_caption("Colored_Triangle_Simulator")

triangle = Colored_Triangle(width, height, rows, cols)
cells = triangle.create_cells()
max_distance = height / (2 * rows)
start_time = pg.time.get_ticks()

while running:
    t = pg.time.get_ticks() - start_time
    for event in pg.event.get():
        """if event.type == pg.MOUSEBUTTONDOWN:
            x, y = event.pos
            for i in range(cols, len(cells)):
                if cells[i].contains_point(x, y):
                    c_l = cells[i - cols + cells[i].row - 2].cell_color
                    c_r = cells[i - cols + cells[i].row - 1].cell_color
                    cells[i].change_color(c_l, c_r)"""
        if event.type == pg.QUIT:
            running = False
    for i in range(cols, len(cells)):
        c_l = cells[i - cols + cells[i].row - 2].cell_color
        c_r = cells[i - cols + cells[i].row - 1].cell_color
        if t > 2000 + (i - cols) * 2:
            cells[i].change_color(c_l, c_r)
    screen.fill("white")
    triangle.draw(screen)
    pg.display.flip()
    clock.tick(60)

pg.quit()

    