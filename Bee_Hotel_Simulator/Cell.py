import pygame as pg
import numpy as np

class Bee_Hotel_Cell():
    def __init__(self, x, y, r):
            self.x = x
            self.y = y
            self.radius = r
            self.occupied = False
            self.visited = False
            self.hole_color = "red"

    def contains_point(self, x, y):
        dx = x - self.x
        dy = y - self.y
        distance = (dx**2 + dy**2)**0.5
        return distance <= self.radius

    def draw_cell(self, screen):
        pg.draw.circle(screen, self.hole_color, (self.x, self.y), self.radius)

class Honeycomb_Cell(Bee_Hotel_Cell):
    cell_color = "yellow"
    def __init__(self, x, y, r, delta_x):
        super().__init__(x, y, r)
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


