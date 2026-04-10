import heapq

def heuristic(a, b):
    return ((a[0] - b[0])**2 + (a[1] - b[1])**2) ** 0.5  #euclidean distance

def a_star_search(warehouse, start, goal, dynamic_obstacles=None):

    open_list = [] #unvisited cells
    heapq.heappush(open_list, (0, start)) #extract smallest cost
    came_from = {start: None}
    cost_so_far = {start: 0}

    while open_list:
        _, current = heapq.heappop(open_list)

        if current == goal:
            path = []
            while current:
                path.append(current)
                current = came_from[current]
            return path[::-1]  

        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1),  #up down moves
                       (-1, -1), (-1, 1), (1, -1), (1, 1)]:  #diagonal moves

            next_node = (current[0] + dx, current[1] + dy)

            if (0 <= next_node[0] < warehouse.grid.shape[0] and 
                0 <= next_node[1] < warehouse.grid.shape[1] and
                not warehouse.is_obstacle(*next_node) and
                (dynamic_obstacles is None or next_node not in dynamic_obstacles.positions)): 
                new_cost = cost_so_far[current] + 1
                if next_node not in cost_so_far or new_cost < cost_so_far[next_node]:
                    cost_so_far[next_node] = new_cost
                    priority = new_cost + heuristic(next_node, goal)
                    heapq.heappush(open_list, (priority, next_node))
                    came_from[next_node] = current
    return [] 
