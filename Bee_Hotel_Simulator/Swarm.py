import pygame as pg
import numpy as np

class Swarm:

    def __init__(self, pos_x, pos_y, width, height, speed = 1, direction_x = -np.pi/6, direction_y = np.pi/2):
        self.pos_x = pos_x
        self.pos_y = pos_y
        self.width = width
        self.height = height
        self.speed = speed
        self.direction_x = direction_x
        self.direction_y = direction_y

    def move(self):
        self.pos_x += self.speed * np.cos(self.direction_x)
        self.pos_y += self.speed * np.sin(self.direction_y)
    
    def wall(self):
        if self.pos_x - 0.5 * self.width < 0 or self.pos_x + 0.5 * self.width > 600:
            self.direction_x = self.direction_x - np.pi/2
            self.direction_y = self.direction_y - np.pi/2