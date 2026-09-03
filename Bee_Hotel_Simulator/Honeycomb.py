import pygame as pg
import numpy as np
from Bee_Hotel_Simulator.Cell import Honeycomb_Cell

class Honeycomb:
    color = "black"
    cells = []
    def __init__(self, width, height, rows, cols):
        self.width = width
        self.height = height
        self.rows = rows
        self.cols = cols

        self.delta_x, self.delta_y = self.calculate_size()

    def calculate_size(self):
        self.delta_x = (self.width - 100) / ((self.cols))
        self.delta_y = (self.height - 100) / (self.rows * 2/(3**0.5))

        return self.delta_x, self.delta_y

    def create_cells(self):
        for row in range(1, self.rows):
            for col in range(1, self.cols):
                x = col * self.delta_x + 50
                y = row * self.delta_y + 50

                if row % 2 == 0:
                    x += 0.5 * self.delta_x
                    
                if row % 2 == 1 and col % 3 == 1 or row % 2 == 0 and col % 3 == 2:
                    self.cells.append(Honeycomb_Cell(x, y, 5 + col % 5, self.delta_x))

    def occupation(self, bee_pos):
        for cell in self.cells:
            distance = np.sqrt((bee_pos[0] - cell.x)**2 + (bee_pos[1] - cell.y)**2)
            if distance <= cell.radius + 3 and cell.visited == False:
                cell.occupied = True
                cell.hole_color = "green"
                cell.visited = True
                return ["in_hole", cell]
        return ["flying", cell]

    def draw(self, screen):
        for cell in self.cells:
            cell.draw_cell(screen)
