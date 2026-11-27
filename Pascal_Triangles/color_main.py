import numpy as np
import pygame as pg
from Colored_Triangle import Colored_Triangle

pg.init()
width = 600; height = 600
rows = 40; cols = 40
running = True
screen = pg.display.set_mode((width, height))
clock = pg.time.Clock()

pg.display.set_caption("Colored_Triangle_Simulator")

triangle = Colored_Triangle(width, height, rows, cols, 1)
cells = triangle.create_cells(1)
start_time = pg.time.get_ticks()
previous_step = -1; first_run = True
for i in range(cols):
    cells[i].changed = True
while running:
    
    for event in pg.event.get():
        if event.type == pg.MOUSEBUTTONDOWN:
            x, y = event.pos
            for i in range(0, cols):
                if cells[i].contains_point(x, y):
                    if i == 0:
                        c_l = cells[cols - 1].cell_color
                        c_r = cells[1].cell_color
                    elif i == cols - 1:
                        c_l = cells[cols - 2].cell_color
                        c_r = cells[0].cell_color
                    else:
                        c_l = cells[i - 1].cell_color
                        c_r = cells[i + 1].cell_color
                    cells[i].change_color_2(c_l, c_r)
                    
                    for cell in cells: 
                        cell.changed = False
                    cells[i].changed = True
                    start_time = pg.time.get_ticks()
                    previous_step = -1
        if event.type == pg.QUIT:
            running = False
    t = pg.time.get_ticks() - start_time
    if t >= 2000:
        step = (t - 2000) // 40

        if step > previous_step:
            next_changed = set()
            for i in range(cols, len(cells)):
                left = cells[i - cells[i].n_l]
                right = cells[i - cells[i].n_r]
                if t > 2000 + (i - cols) * 2:
                    if first_run or left.changed or right.changed:
                        c_l = left.cell_color
                        c_r = right.cell_color
                        cells[i].change_color_2(c_l, c_r)
                        next_changed.add(i)
            # oude golf verwijderen
            for i in range(cols, len(cells)):
                cells[i].changed = False

            # nieuwe golf activeren
            for i in next_changed:
                cells[i].changed = True

            previous_step = step
            if first_run:
                first_run = False
    screen.fill("white")
    triangle.draw(screen)
    pg.display.flip()
    clock.tick(60)

pg.quit()

    