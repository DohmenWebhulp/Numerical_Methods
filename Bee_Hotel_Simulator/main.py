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

pg.display.set_caption("Bee Hotel Simulator")

honeycomb = Honeycomb(width, height, 20, 20)
honeycomb.create_cells()

swarm = Swarm(120, 120, 200, 200, 0.3)

bees = []
n = 10
for i in range(n):
    x = np.random.uniform(0, width)
    y = np.random.uniform(0, height)
    bees.append(HoneyBee(swarm.pos_x, swarm.pos_y + (swarm.height/2) * (-1)**i * (i % n)/n, 40, np.random.uniform(1.5, 3), np.random.uniform(0, 2 * np.pi)))
    bees.append(HoneyBee(swarm.pos_x + (swarm.width/2) * (-1)**i * (i % n)/n, swarm.pos_y, 40, np.random.uniform(1.5, 3), np.random.uniform(0, 2 * np.pi)))
    bees.append(SolitaryBee(np.random.randint(0, 400), np.random.randint(500, 550), 80, np.random.uniform(0.5, 1), -np.pi/6))

while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
    screen.fill("white")
    swarm.draw(screen)
    honeycomb.draw(screen)
    for bee in bees:
        if bee.state == "flying":
            [bee.state, cell] = honeycomb.occupation((bee.pos_x, bee.pos_y))
            if bee.state == "in_hole":
                bee.current_cell = cell
                bee.hole_start_time = pg.time.get_ticks()
        if isinstance(bee, HoneyBee):
            bee.update(swarm)
        bee.update()
        bee.draw(screen, bee_image)
    swarm.update()
    pg.display.flip()
    clock.tick(60)

pg.quit()

    