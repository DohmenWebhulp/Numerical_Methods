import pygame as pg
import numpy as np
from Bee_Hotel_Simulator.Cell import Bee_Hotel_Cell

class Bee_Hotel_Geometry:
    color = "black"
    def __init__(self, width, height, geometry):

        #Afmetingen van het hotel w_H en h_H
        self.width = width
        self.height = height

        #Vorm of geometrie van het hotel g
        self.geometry = geometry

    def draw(self, screen):
        pg.draw.rect(screen, "yellow", (0, 0, self.width, self.height), 1)

class Bee_Hotel_Pattern:
    color = "black"
    cells = []
    def __init__(self, width, height, rows, cols, pattern, radius):

        #Reikwijdte van het patroon w_p en h_p (float)
        self.width = width
        self.height = height
        self.rows = rows
        self.cols = cols

        #Afstand tussen gaten in x- en y-richting d_x en d_y (float)
        self.margin = 100
        self.delta_x, self.delta_y = self.calculate_size()

        #Patroon in hout p (string)
        self.pattern = pattern

        #Radius van de gaten r (float)
        self.radius = radius
        
    def calculate_size(self):
        self.delta_x = (self.width - 2 * self.margin) / (self.cols - 1)
        self.delta_y = (self.height - 2 * self.margin) / (self.rows - 1)

        return self.delta_x, self.delta_y

    def create_cells(self):
        for row in range(0, self.rows):
            for col in range(0, self.cols):
                x = col * self.delta_x + self.margin
                y = row * self.delta_y + self.margin
                self.cells.append(Bee_Hotel_Cell(x, y, 4 * (row + 1)))

    def occupation(self, bee_pos):
        for cell in self.cells:
            distance = np.sqrt((bee_pos[0] - cell.x)**2 + (bee_pos[1] - cell.y)**2)
            if distance <= cell.radius + 3 and cell.visited == False:
                cell.occupied = True
                cell.cell_color = "green"
                cell.visited = True
                return ["in_hole", cell]
        return ["flying", cell]

    def draw(self, screen):
        for cell in self.cells:
            cell.draw_cell(screen)