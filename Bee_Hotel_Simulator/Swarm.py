import pygame as pg
import numpy as np

class Swarm:

    def __init__(self, pos_x, pos_y, width, height, speed = 1, direction = np.pi/6):
        self.pos_x = pos_x
        self.pos_y = pos_y
        self.width = width
        self.height = height
        self.speed = speed
        self.direction = direction

    def move(self):
        self.pos_x += self.speed * np.cos(self.direction)
        self.pos_y += self.speed * np.sin(self.direction)
    
    def wall(self):
        if self.pos_x - 0.5 * self.width < 0 or self.pos_x + 0.5 * self.width > 600:
            self.direction = np.pi - self.direction
        if self.pos_y - 0.5 * self.height < 0 or self.pos_y + 0.5 * self.height > 600:
            self.direction = -self.direction

    def update(self):
        self.move()
        self.wall()

    def draw(self, screen):
        pg.draw.polygon(screen, "blue", [(self.pos_x - 0.5 * self.width, self.pos_y + 0.5 * self.width), (self.pos_x - 0.5 * self.width, self.pos_y - 0.5 * self.width), (self.pos_x + 0.5 * self.width, self.pos_y - 0.5 * self.width), (self.pos_x + 0.5 * self.width, self.pos_y + 0.5 * self.width)], 2)