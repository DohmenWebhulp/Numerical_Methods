import numpy as np
import pygame as pg
import Bee_Hotel_Simulator.Cell as Cell

class Bee():
    
    width = 600
    height = 600

    def __init__(self, part, whole, counter, amplitude = 100, movement = "horizontal"):
        
        self.part = part
        self.whole = whole
        self.amplitude = amplitude
        self.movement = movement
        self.direction, self.x_0, self.y_0 = self.set_direction_and_start_pos()
        self.pos_x = self.x_0; self.pos_y = self.y_0
        self.state = "flying"
        self.hole_start_time = 0
        self.current_cell = None
        self.counter = counter
        self.frequency = 2
        self.time = 0

    def set_direction_and_start_pos(self):
        if self.movement == "biological":
            self.direction = np.random.uniform(0, 2 * np.pi)
            self.x_0 = np.random.uniform(100, 400); self.y_0 = np.random.uniform(100, 400)
        elif self.movement == "horizontal":
            self.direction = 0
            self.x_0 = self.width / 2; self.y_0 = (self.height / self.whole) * (self.part + 1)
            self.amplitude = self.x_0 - 10
        elif self.movement == "vertical":
            self.direction = np.pi / 2
            self.x_0 = (self.width / self.whole) * (self.part + 1); self.y_0 = self.height / 2
            self.amplitude = self.y_0 - 10
        elif self.movement == "hexagonal":
            self.direction = np.pi / 3
            if self.whole % 2 == 1:
                m = np.floor(self.whole / 2)
            else:
                m = self.whole / 2
            if self.part < m:
                self.x_0 = 2 * (self.width / self.whole) * (self.part % m + 1); self.y_0 = self.height / 4 
            else:
                self.x_0 = 2 * (self.width / self.whole) * (self.part % m + 1); self.y_0 = 3 * self.height / 4
            self.amplitude = 100
        elif self.movement == "diagonal":
            self.direction = 3 * np.pi / 4
            self.x_0 = (self.width / self.whole) * (self.part + 1)
            self.y_0 = (self.height / self.whole) * (self.part + 1)
            self.amplitude = np.min([self.x_0 - 10, self.y_0 - 10, self.width - self.x_0 - 10, self.height - self.y_0 - 10])

        return self.direction, self.x_0, self.y_0
    
    def move(self, dt):

        omega = 2 * np.pi * self.frequency
        self.time += dt
        self.pos_x = self.x_0 + self.amplitude * np.sin(omega * self.time) * np.cos(self.direction)
        self.pos_y = self.y_0 + self.amplitude * np.sin(omega * self.time) * np.sin(self.direction)
    
        self.counter += 1
        
        # Iedere 60 frames richting veranderen
        if abs(self.time % (1/self.frequency)) < dt:
            if self.movement == "biological":
                self.direction = np.random.uniform(0, 2 * np.pi)
            elif self.movement == "hexagonal":
                self.direction = (self.direction + (np.pi / 3)) % (2 * np.pi)
            print(self.direction)
            self.counter = 0
        
    def wall(self):
        if self.pos_x < 0 or self.pos_x > 600:
            self.direction = np.pi - self.direction
        if self.pos_y < 0 or self.pos_y > 600:
            self.direction = -self.direction

    def update(self, dt):
        if self.state == "in_hole":
            now = pg.time.get_ticks()
            if now - self.hole_start_time >= 100:
                self.state = "flying"
                self.current_cell.hole_color = "yellow"
                self.current_cell.occupied = False
                self.current_cell = None
                self.counter += 1
        else:
            self.move(dt)
        self.wall()

    def draw(self, screen, image):
        screen.blit(image, (self.pos_x, self.pos_y))

class SolitaryBee(Bee):
    def __init__(self, part, whole, counter, amplitude = 100, movement = "horizontal"):
        super().__init__(part, whole, counter, amplitude, movement)
        self.state = "flying"

    def move(self, dt):
            
        self.pos_x += self.amplitude * np.cos(self.direction)
        self.pos_y += self.amplitude * np.sin(self.direction)

class HoneyBee(Bee):
    def __init__(self, part, whole, counter, amplitude = 100, movement = "horizontal"):
        super().__init__(part, whole, counter, amplitude, movement)
        self.state = "flying"