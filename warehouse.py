import numpy as np

def tuple_to_int(tup):
        if len(tup) == 1:
            return tup[0]
        else:
            return tup[0] * (10 ** (len(tup) - 1)) + tuple_to_int(tup[1:])

class Warehouse:
    def __init__(self, rows, cols):
        self.grid = np.zeros((rows, cols), dtype=int)  

    
    def add_obstacle(self, x, y,dtype=int):
       
        if 0 <= x < self.grid.shape[0] and 0 <= y < self.grid.shape[1]:
            self.grid[x, y] = 1

    def is_obstacle(self, x, y):
        return self.grid[x, y] == 1

