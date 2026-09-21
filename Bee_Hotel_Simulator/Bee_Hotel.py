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

    def draw(self, screen, shape):
        pg.draw.rect(screen, "yellow", (0, 0, self.width, self.height), 1)

class Bee_Hotel_Pattern:
    color = "black"
    cells = []
    def __init__(self, width, height, rows, cols, pattern, radius):

        #Reikwijdte van het patroon w_p en h_p (float)
        self.width = width
        self.height = height

        #Aantal gaten in x- en y-richting n_x en n_y (int)
        self.rows = rows
        self.cols = cols

        #Afstand tussen gaten in x- en y-richting d_x en d_y (float)
        self.margin = 200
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
                self.cells.append(Bee_Hotel_Cell(x, y, self.radius * (row + 1)))
    
    def create_cells_2(self):
        for i in range(0, self.rows * self.cols):
            x = np.random.uniform(self.margin, self.width - self.margin)
            y = np.random.uniform(self.margin, self.height - self.margin)
            self.cells.append(Bee_Hotel_Cell(x, y, 2 * np.random.choice([6, 8])))
        
        #Holes can not overlap

        for cell in self.cells:
            for other_cell in self.cells:
                if cell != other_cell:
                    distance = np.sqrt((cell.x - other_cell.x)**2 + (cell.y - other_cell.y)**2)
                    if distance < cell.radius + other_cell.radius + 5:
                        self.cells.remove(other_cell)
    
    def create_cells_3(self):
        r = self.width/2 - self.margin
        for j in range(1, self.rows + 1):
            for i in range(0, self.rows * self.cols):
                angle = 2 * np.pi * i / (self.rows * self.cols)
                x = self.width/2 + (j / self.rows) * r * np.cos(angle)
                y = self.height/2 + (j / self.rows) * r * np.sin(angle)
                self.cells.append(Bee_Hotel_Cell(x, y, 2 * np.random.choice([2, 4, 6])))

    def occupation(self, bee_pos):
        for cell in self.cells:
            distance = np.sqrt((bee_pos[0] - cell.x)**2 + (bee_pos[1] - cell.y)**2)
            if distance <= cell.radius + 5 and cell.visited == False:
                cell.occupied = True
                cell.hole_color = "green"
                cell.visited = True
                return ["in_hole", cell]
        return ["flying", cell]

    def draw(self, screen):
        for cell in self.cells:
            cell.draw_cell(screen)
        pg.draw.circle(screen, "black", (self.width/2, self.height/2), self.width/2 - self.margin, 1)