import pygame as pg
import numpy as np
import math 
from Honeycomb import Honeycomb
from Bee import Bee, HoneyBee, SolitaryBee

pg.init()
width = 600; height = 600
running = True
screen = pg.display.set_mode((width, height))
clock = pg.time.Clock()

bee_image = pg.image.load("Bee_Hotel_Simulator/bee.png").convert_alpha()
rect = bee_image.get_bounding_rect()

bee_image = bee_image.subsurface(rect).copy()
bee_image = pg.transform.scale(bee_image, (15, 15))

pg.display.set_caption("Honeycomb simulator")

honeycomb = Honeycomb(width, height, 20, 20)
honeycomb.create_cells()
n = int(input("Enter the number of bees (default is 10): ") or 10)
movement = input(("Enter the movement pattern of the bees (biological, horizontal, vertical, hexagonal, diagonal) (default is horizontal): ")) or "horizontal"
bees = []
for i in range(n):
    x = np.random.uniform(0, width)
    y = np.random.uniform(0, height)
    print("Before HoneyBee:", movement)
    bees.append(HoneyBee(i, n, 40, movement = movement))
    #bees.append(SolitaryBee(np.random.randint(0, 400), np.random.randint(500, 550), 80, np.random.uniform(0.5, 1), -np.pi/6))

while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
    screen.fill("white")
    honeycomb.draw(screen)
    dt = clock.tick(60) / 1000
    for bee in bees:
        if bee.state == "flying":
            [bee.state, cell] = honeycomb.occupation((bee.pos_x, bee.pos_y))
            if bee.state == "in_hole":
                bee.current_cell = cell
                bee.hole_start_time = pg.time.get_ticks()
        bee.update(dt)
        bee.draw(screen, bee_image)
    pg.display.flip()
    clock.tick(60)

pg.quit()

    