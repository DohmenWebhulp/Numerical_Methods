import numpy as np
import pygame as pg
import Cell as Cell

class Bee():
    
    def __init__(self, pos_x, pos_y, counter, speed = 1, direction = 0):
        self.pos_x = pos_x
        self.pos_y = pos_y
        self.speed = speed
        self.direction = direction
        self.state = "flying"
        self.hole_start_time = 0
        self.current_cell = None
        self.counter = counter
    
    def move(self):
        
        self.pos_x += self.speed * np.cos(self.direction)
        self.pos_y += self.speed * np.sin(self.direction)

        # Counter verhogen
        self.counter += 1

        # Iedere 60 frames richting veranderen
        if self.counter >= 120:
            self.direction = np.random.uniform(0, 2 * np.pi)
            self.counter = 0

    def wall(self):
        if self.pos_x < 0 or self.pos_x > 600:
            self.direction = np.pi - self.direction
        if self.pos_y < 0 or self.pos_y > 600:
            self.direction = -self.direction

    def update(self):
        if self.state == "in_hole":
            now = pg.time.get_ticks()
            if now - self.hole_start_time >= 3000:
                self.state = "flying"
                self.current_cell.hole_color = "yellow"
                self.current_cell.occupied = False
                self.current_cell = None
        else:
            self.move()
        self.wall()

    def draw(self, screen, image):
        screen.blit(image, (self.pos_x, self.pos_y))
        #pg.draw.circle(screen, "yellow", (int(self.pos_x), int(self.pos_y)), 3)

class SolitaryBee(Bee):
    def __init__(self, pos_x, pos_y, counter, speed = 1, direction = 0):
        super().__init__(pos_x, pos_y, counter, speed, direction)
        self.state = "flying"

    def move(self):
            
        self.pos_x += self.speed * np.cos(self.direction)
        self.pos_y += self.speed * np.sin(self.direction)

class HoneyBee(Bee):
    def __init__(self, pos_x, pos_y, counter, speed = 1, direction = 0):
        super().__init__(pos_x, pos_y, counter, speed, direction)
        self.state = "flying"

    def move(self, swarm):
        self.pos_x += swarm.pos_x
        self.pos_y += swarm.pos_y

    def update(self, swarm):
        self.move(swarm)
        self.wall()

    def stay_in_swarm(self, swarm):
        if self.pos_x < swarm.pos_x - 0.5 * swarm.width or self.pos_x > swarm.pos_x + 0.5 * swarm.width:
            self.direction = np.pi - self.direction
        if self.pos_y < swarm.pos_y - 0.5 * swarm.height or self.pos_y > swarm.pos_y + 0.5 * swarm.height:
            self.direction = -self.direction