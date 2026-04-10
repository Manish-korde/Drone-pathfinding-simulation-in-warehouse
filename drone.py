import pygame
import time

class Drone:
    def __init__(self,start_pos,speed=1):
        self.position=start_pos
        self.speed=speed
        self.path=[]
        self.path_index=0

    def set_path(self,path):
        if path:
            self.path =path
            self.path_index =0
            print(f"new path {self.path}")

    def move(self):
        if self.path and self.path_index < len(self.path):
            next_position= self.path[self.path_index]
            if self.position ==next_position:
                self.path_index +=1
            else:
                self.position =next_position
                print(f"moving to new path {self.path}")
            time.sleep(0.3)

    def draw(self, screen, cell_size):
        pygame.draw.rect(screen, (0,0,255),(self.position[0]*cell_size, self.position[1]*cell_size, cell_size, cell_size))
