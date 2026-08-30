import pygame as pg
import numpy as np

class Cell:
    cell_color = "orange"
    def __init__(self, x, y, r, delta_x):
        self.x = x
        self.y = y
        self.radius = r
        self.occupied = False
        self.visited = False
        self.size = delta_x
        self.hor_size = self.size * 0.5
        self.ver_size = self.size * (3**0.5)/2
        self.hole_color = "red"

    def change_color(self):
        if self.occupied:
            self.hole_color = "green"
        else:
            self.hole_color = "red"

    def draw_cell(self, screen):
        pg.draw.polygon(screen, self.cell_color, [(self.x - self.size, self.y), (self.x - self.hor_size, self.y - self.ver_size), (self.x + self.hor_size, self.y - self.ver_size), (self.x + self.size, self.y), (self.x + self.hor_size, self.y + self.ver_size), (self.x - self.hor_size, self.y + self.ver_size)], 1)
        pg.draw.circle(screen, self.hole_color, (self.x, self.y), self.radius)