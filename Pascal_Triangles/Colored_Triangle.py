import pygame as pg
import numpy as np

class Colored_Triangle():
    cells = []
    def __init__(self, width, height, rows, cols, direction = 1):
            self.width = width
            self.height = height
            self.rows = rows
            self.cols = cols
            self.direction = direction

            self.delta_x, self.delta_y = self.calculate_size()

    def calculate_size(self):
            self.delta_x = self.width / (np.sqrt(3) * self.cols)
            self.delta_y = self.height / (2 * self.rows)
    
            return self.delta_x, self.delta_y
    
    def create_cells(self, option = 1):
        for row in range(1, self.rows + 1):
            if row % 2 == 0:   
                self.col_start = int(row / 2)
                self.col_end = int(self.cols - (row / 2))
            else:
                self.col_start = int((row + 1)/2)
                self.col_end = int(self.cols - ((row - 1) / 2))
            for col in range(self.col_start, self.col_end + 1):
                x = col * self.delta_y * np.sqrt(3) + 10
                y = row * 1.5 * self.delta_y + 60

                if row % 2 == 0:
                    x += 0.5 * np.sqrt(3) * self.delta_y
                
                self.cells.append(Colored_Cell(x, y, self.delta_y, row, col, self.cols, option))

        return self.cells

    def draw(self, screen):
        for cell in self.cells:
            cell.draw_cell(screen)

class Colored_Cell():

    def __init__(self, x, y, size, row, col, cols, option):
            self.x = x
            self.y = y
            self.n_l = cols - row + 2 if row > 1 else 0
            self.n_r = cols - row + 1 if row > 1 else 0
            self.row = row
            self.col = col
            self.size = size
            self.changed = False
            self.hor_size = self.size * (3**0.5)/2
            self.ver_size = self.size * 0.5
            self.cell_color, self.cell_number = self.set_color(option)
    
    def set_color(self, option):

        if self.row == 1:
            if option == 1:
                self.cell_color = np.random.choice(["red", "blue", "yellow", "green", "orange"])
            if option == 2: 
                if self.col % 2 == 0:
                    self.cell_color = "red"
                else:
                    self.cell_color = "yellow"
            if option == 3: 
                if self.col % 3 == 0:
                    self.cell_color = "red"
                elif self.col % 3 == 1:
                    self.cell_color = "yellow"
                else:
                    self.cell_color = "blue"
        else:
            self.cell_color = "gray"

        self.cell_number = self.converse_color_to_number(self.cell_color)

        return self.cell_color, self.cell_number
    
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

    def converse_color_to_number(self, color):
        if color == "blue":
            return 0
        elif color == "red":
            return 1
        elif color == "yellow":
            return 2
        elif color == "green":
            return 3
        elif color == "orange":
            return 4
        else:
            return None

    def change_color_2(self, c_l, c_r):
        c = self.converse_color_to_number(c_l) + self.converse_color_to_number(c_r)
        if c % 5 == 0:
            self.cell_color = "blue"
        elif c % 5 == 1:
            self.cell_color = "red"
        elif c % 5 == 2:
            self.cell_color = "yellow"   
        elif c % 5 == 3:
            self.cell_color = "green"
        else:
            self.cell_color = "orange"
    def draw_cell(self, screen):
        pg.draw.polygon(screen, self.cell_color, self.get_vertices())
        pg.draw.polygon(screen, "black", self.get_vertices(), 1)
