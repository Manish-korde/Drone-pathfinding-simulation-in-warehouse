import random

class Moving_obj:
    def __init__(self,warehouse,num_obstacles=6,frames=10):
        self.warehouse=warehouse
        self.positions=[]
        self.num_obstacles=num_obstacles
        self.frames=frames
        self.frame_cnt=0

        for _ in range(num_obstacles):
            while True:
                pos=(random.randint(0,9), random.randint(0,9))
                
                if not self.warehouse.is_obstacle(*pos) and pos not in self.positions:
                    self.positions.append(pos)
                    break

    def move_obj(self):
        self.frame_cnt +=1
        if self.frame_cnt<self.frames:
            return
        self.frame_cnt=0

        new_positions=[]
        for pos in self.positions:
            x,y=random.choice([(-1,0),(1,0),(0,-1),(0,1)])
            new_pos =(pos[0]+x,pos[1]+y)

            if(0 <=new_pos[0]< 9 and 0 <=new_pos[1]< 9 
               and not self.warehouse.is_obstacle(*new_pos) 
               and new_pos not in self.positions):

                new_positions.append(new_pos)
            else:
                new_positions.append(pos)

        self.positions=new_positions
