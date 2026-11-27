import pygame as pg
import numpy as np
from Bee import Bee, HoneyBee, SolitaryBee
from Bee_Hotel import Bee_Hotel_Geometry, Bee_Hotel_Pattern

pg.init()
width = 700; height = 700
running = True
screen = pg.display.set_mode((width, height))
clock = pg.time.Clock()

bee_image = pg.image.load("Bee_Hotel_Simulator/bee.png").convert_alpha()
rect = bee_image.get_bounding_rect()

bee_image = bee_image.subsurface(rect).copy()
bee_image = pg.transform.scale(bee_image, (15, 15))

movement = input(("Enter the movement pattern of the bees (biological, horizontal, vertical, hexagonal, diagonal) (default is horizontal): ")) or "horizontal"

pg.display.set_caption("Bee Hotel Simulator")
holes_hor = 4; holes_ver = 4
pattern = Bee_Hotel_Pattern(width, height, holes_hor, holes_ver, "square", 3)
pattern.create_cells_3()

bees = []
for i in range(holes_hor * holes_ver):
    x = np.random.uniform(0, width)
    y = np.random.uniform(0, height)
    bees.append(SolitaryBee(i, holes_hor * holes_ver, 100, movement = movement))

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
        bee.update(dt=clock.get_time() / 1000)
        bee.draw(screen, bee_image)
    pg.display.flip()
    clock.tick(60)

pg.quit()

    