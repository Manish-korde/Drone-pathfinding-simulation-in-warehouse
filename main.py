import pygame
import sys
from drone import Drone
import random 
from pathfinding import a_star_search
from warehouse import Warehouse, tuple_to_int
from moving_obstacle import Moving_obj

width ,height=600,600
grid_size=20
cell_size=width//grid_size
white=(255,255,255)
red=(255,0,0)
blue=(0,0,255)
green=(0,225,0)

pygame.init()
screen=pygame.display.set_mode((600,600))
clock = pygame.time.Clock()

warehouse = Warehouse(grid_size, grid_size)
def tuple_to_int(tup):
        if len(tup) == 1:
            return tup[0]
        else:
            return tup[0] * (10 ** (len(tup) - 1)) + tuple_to_int(tup[1:])

 
    
for _ in range(10):
    x, y = random.randint(0, grid_size - 1), random.randint(0, grid_size - 1)
    warehouse.add_obstacle(x, y)        
                

workers=Moving_obj(warehouse, num_obstacles=3)

drone =Drone(start_pos=(0,0))

targets = [(9, 14, 1)]
targets.sort(key=lambda x: x[2])
current_target_index = 0
all_targets_reached = False  

def draw_targets(screen, targets, current_target_index):
    for y, x, priority in targets:
        color = red if priority == 1 else blue
        pygame.draw.rect(screen, color, (x * cell_size, y * cell_size, cell_size, cell_size))

def find_path(start, end):
    return a_star_search(warehouse, start, end, workers)

drone.set_path(find_path(drone.position, (targets[current_target_index][0], targets[current_target_index][1])))


COLORS = {
    "empty": (220, 220, 220), 
    "obstacle": (255, 225, 0), 
    "moving_obstacle": (255, 165, 0),  
    "drone": (0, 0, 255),  
}

def draw_grid(screen, warehouse, drone, workers):
    screen.fill((255, 255, 255))  
    for x in range(warehouse.grid.shape[0]):
        for y in range(warehouse.grid.shape[1]):
            rect =pygame.Rect(y * cell_size, x * cell_size, cell_size, cell_size)
            if warehouse.is_obstacle(x, y):
                pygame.draw.rect(screen, COLORS["obstacle"], rect) 
            elif (x, y) in workers.positions:
                pygame.draw.rect(screen, COLORS["moving_obstacle"], rect)  
            elif (x, y) == drone.position:
                pygame.draw.rect(screen, COLORS["drone"], rect)  
            else:
                pygame.draw.rect(screen, COLORS["empty"], rect, 1)  
    pygame.display.flip()

run=True
while run:
    screen.fill(white)
    if all_targets_reached==False:
        workers.move_obj()
        draw_grid(screen, warehouse, drone, workers)
        draw_targets(screen, targets, current_target_index)  
    if all_targets_reached==False:
        if drone.position in workers.positions or warehouse.is_obstacle(*drone.position):
            print("obstacle in way! recalculating path....") 
            drone.set_path(find_path(drone.position, (targets[current_target_index][0], targets[current_target_index][1])))
        if current_target_index < len(targets):
            drone.move()
            if drone.position == (targets[current_target_index][0], targets[current_target_index][1]):
                print(f"Target{current_target_index+1} reached!")
                current_target_index +=1
                if current_target_index< len(targets):
                    drone.set_path(find_path(drone.position, (targets[current_target_index][0], targets[current_target_index][1])))             
                else:
                    print("all targets reached.")
                    all_targets_reached=True
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
    pygame.display.flip()
    clock.tick(3) 

pygame.quit()
sys.exit()
