import pygame as pg
import numpy as np
import math 
from Bee import Bee, HoneyBee, SolitaryBee
from Bee_Hotel import Bee_Hotel_Geometry, Bee_Hotel_Pattern

pg.init()
width = 600; height = 600
running = True
screen = pg.display.set_mode((width, height))
clock = pg.time.Clock()

bee_image = pg.image.load("Bee_Hotel_Simulator/bee.png").convert_alpha()
rect = bee_image.get_bounding_rect()

bee_image = bee_image.subsurface(rect).copy()
bee_image = pg.transform.scale(bee_image, (15, 15))

pg.display.set_caption("Bee Hotel Simulator")

pattern = Bee_Hotel_Pattern(width, height, 4, 4, "square", 8)
pattern.create_cells()

bees = []
n = 10
for i in range(n):
    x = np.random.uniform(0, width)
    y = np.random.uniform(0, height)
    bees.append(HoneyBee(np.random.randint(0, 40), np.random.randint(0, 40), 40, np.random.uniform(1.5, 3), np.random.uniform(0, 2 * np.pi)))
    bees.append(SolitaryBee(np.random.randint(0, 400), np.random.randint(500, 550), 80, np.random.uniform(0.5, 1), -np.pi/6))

while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
    screen.fill("white")
    pattern.draw(screen)
    for bee in bees:
        if bee.state == "flying":
            [bee.state, cell] = pattern.occupation((bee.pos_x, bee.pos_y))
            if bee.state == "in_hole":
                bee.current_cell = cell
                bee.hole_start_time = pg.time.get_ticks()
        bee.update()
        bee.draw(screen, bee_image)
    pg.display.flip()
    clock.tick(60)

pg.quit()

    