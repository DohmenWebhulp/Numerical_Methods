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
            self.delta_x = self.width / (np.sqrt(3) * self.cols)
            self.delta_y = self.height / (2 * self.rows)
    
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
                x = col * self.delta_y * np.sqrt(3) + 10
                y = row * 1.5 * self.delta_y + 60

                if row % 2 == 0:
                    x += 0.5 * np.sqrt(3) * self.delta_y
                
                self.cells.append(Colored_Cell(x, y, self.delta_y, row))

        return self.cells

    def draw(self, screen):
        for cell in self.cells:
            cell.draw_cell(screen)

class Colored_Cell():

    def __init__(self, x, y, size, row):
            self.x = x
            self.y = y
            self.row = row
            self.occupied = False
            self.visited = False
            self.size = size
            self.hor_size = self.size * (3**0.5)/2
            self.ver_size = self.size * 0.5
            self.cell_color = self.set_color()
    
    def set_color(self):
        if self.row == 1:
            self.cell_color = np.random.choice(["red", "blue", "yellow"])
        else:
            self.cell_color = "gray"

        return self.cell_color
    
    def get_vertices(self):
         return [
            (self.x, self.y - self.size),
            (self.x + self.hor_size, self.y - self.ver_size),
            (self.x + self.hor_size, self.y + self.ver_size),
            (self.x, self.y + self.size),
            (self.x - self.hor_size, self.y + self.ver_size),
            (self.x - self.hor_size, self.y - self.ver_size)
        ]

    def contains_point(self, px, py):

        vertices = self.get_vertices()

        inside = False

        j = len(vertices) - 1

        for i in range(len(vertices)):
            xi, yi = vertices[i]
            xj, yj = vertices[j]

            if ((yi > py) != (yj > py)) and \
            (px < (xj - xi) * (py - yi) / (yj - yi) + xi):
                inside = not inside

            j = i

        return inside

    def change_color(self, c_l, c_r):
        b = "blue"; r = "red"; y = "yellow"

        if (c_l == b and c_r == b) or (c_l == r and c_r == y) or (c_l == y and c_r == r):
            self.cell_color = "blue"
        elif c_l == r and c_r == r or (c_l == b and c_r == y) or (c_l == y and c_r == b):
            self.cell_color = "red"
        elif c_l == y and c_r == y or (c_l == b and c_r == r) or (c_l == r and c_r == b):
            self.cell_color = "yellow"
        else:
            self.cell_color = "gray"
    
    def draw_cell(self, screen):
        pg.draw.polygon(screen, self.cell_color, self.get_vertices())
        pg.draw.polygon(screen, "black", self.get_vertices(), 1)