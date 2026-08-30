import pygame as pg
import numpy as np

class Colored_Triangle():
    cells = []
    def __init__(self, width, height, rows, cols):
            self.width = width
            self.height = height
            self.rows = rows
            self.cols = cols
    
            self.delta_x, self.delta_y = self.calculate_size()
    
    def calculate_size(self):
            self.delta_x = (self.width - 100) / (np.sqrt(3) * self.cols)
            self.delta_y = (self.height - 100) / (2 * self.rows)
    
            return self.delta_x, self.delta_y
    
    def create_cells(self):
        for row in range(1, self.rows + 1):
            if row % 2 == 0:   
                row_start = int(row / 2)
                row_end = int(self.cols - (row / 2) + 1)
            if row % 2 == 1:
                row_start = int((row + 1)/2)
                row_end = int(self.cols - ((row - 1) / 2) + 1)
            for col in range(row_start, row_end):
                x = col * self.delta_y * np.sqrt(3) + 50
                y = row * 1.5 * self.delta_y + 50

                if row % 2 == 0:
                    x += 0.5 * np.sqrt(3) * self.delta_y
                
                self.cells.append(Colored_Cell(x, y, 5 + col % 5, self.delta_y, row))

    def draw(self, screen):
        for cell in self.cells:
            cell.draw_cell(screen)

class Colored_Cell():

    def __init__(self, x, y, r, size, row):
            self.x = x
            self.y = y
            self.radius = r
            self.occupied = False
            self.visited = False
            self.size = size
            self.hor_size = self.size * (3**0.5)/2
            self.ver_size = self.size * 0.5
            self.cell_color = self.set_color(row)
    
    def set_color(self, row):
        if row == 1:
            self.cell_color = np.random.choice(["red", "blue", "yellow"])
        else:
            self.cell_color = "gray"

        return self.cell_color
    
    def draw_cell(self, screen):
        pg.draw.polygon(screen, self.cell_color, [(self.x, self.y - self.size), (self.x + self.hor_size, self.y - self.ver_size), (self.x + self.hor_size, self.y + self.ver_size), (self.x, self.y + self.size), (self.x - self.hor_size, self.y + self.ver_size), (self.x - self.hor_size, self.y - self.ver_size)])
        pg.draw.polygon(screen, "black", [(self.x, self.y - self.size), (self.x + self.hor_size, self.y - self.ver_size), (self.x + self.hor_size, self.y + self.ver_size), (self.x, self.y + self.size), (self.x - self.hor_size, self.y + self.ver_size), (self.x - self.hor_size, self.y - self.ver_size)], 1)