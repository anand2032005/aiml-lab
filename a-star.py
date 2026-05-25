import heapq

class Node:
    def __init__(self,position,parent=None):
        self.position = position
        self.parent = parent
        self.f = 0
        self.g = 0
        self.h = 0
    def __lt__(self, other):
        return self.f < other.f

def heuristic(a,b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def a_start(grid,start,end):
    open_list = []
    closed_list = set()

    start_node = Node(start)
    goal_node = Node(end)

    heapq.heappush(open_list,start_node)

    while open_list:
        current_node = heapq.heappop(open_list)
        closed_list.add(current_node.position)

        if current_node.position == goal_node.position:
            path = []
            while current_node:
                path.append(current_node.position)
                current_node = current_node.parent
            return path[::-1]
    
        neighbours = [(0,1),(0,-1),(1,0),(-1,0)]
        for neighbour in neighbours:
            new_pos = (current_node.position[0] + neighbour[0],current_node.position[1] + neighbour[1])

            if new_pos[0] < 0 or new_pos[0] > len(grid) - 1 or new_pos[1] < 0 or new_pos[1] > len(grid[0]) - 1:
                continue

            if grid[new_pos[0]][new_pos[1]] != 0:
                continue

            node = Node(new_pos,current_node)
            node.g = current_node.g + 1
            node.h = heuristic(node.position,goal_node.position)
            node.f = node.g + node.h

            if add_to_open_list(open_list,node):
                heapq.heappush(open_list,node)
    return None

def add_to_open_list(open_list,neighbour):
    for node in open_list:
        if node.position == neighbour and neighbour.g > node.g:
            return False
    return True

grid = [ 
    [0, 1, 0, 0, 0, 0], 
    [0, 0, 0, 1, 1, 0], 
    [0, 0, 0, 1, 0, 0], 
    [0, 1, 1, 0, 0, 0], 
    [0, 1, 0, 0, 0, 0], 
    [0, 0, 1, 0, 0, 0] 
] 
 
start = (0, 0) 
goal = (3, 4)

path = a_start(grid,start,goal)
print(path)