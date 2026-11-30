#Grid comes from mazesolver.maze.parse_maze / load_maze: a list of equal-length row strings
#with exactlu one 'S' and one 'E'. Posiitons are 0-based (row, col) tuples,
#so grid[row][col] is the character there

from structures.stack import LinkedStack
from structures.linked_queue import LinkedQueue
from mazesolver.maze import WALL, START, EXIT, find_cell

#Order matter for DFS as it tries neighbors in this order
#Down, right, up, left
DIRECTIONS = ((1,0), (0,1), (-1,0), (0,-1)) 

class SolveResult: 
    #What it finds
    #Path: list of (row, col) from S to E inclusive, or None if no path 
    #Explored: number of cells the solver visited (marked), including S
    #max_size: the largest the solver's stack (or queue) got 

    __slots__ = ("path", "explored", "max_size")

    def __init__(self, path, explored, max_size): 
        self.path = path 
        self.explored = explored
        self.max_size = max_size

    @property 
    def moves(self):
        #Number of steps from S to E
        return None if self.path is None else len(self.path) -1 

    def __repr__(self):
        return (f"SolveResult(moves={self.moves}, explored={self.explored}, " f"max_size={self.max_size})")

def solve_dfs(grid, on_step = None): 
    #Depth first search with a LinkedStack. 
    #How it works: 
    #Push S and mark it visited 
    #Peek at the top cell. If it is E, the stack (bottom to top) is the path
    #Otherwise push the first open, unvisited neighbor (in DIRECTIONS order) and mark it visited
    #If there is no such neighbor its a dead end: pop
    #If the stack empties there is no path

    #EVery cell is marked when pushed and never pushed again, so the search always 
    #finsihes even in mazes with loops. The path it finds
    #is valid but not neccessarily the shortest

    height, width = len(grid), len(grid[0]) 
    start = find_cell(grid, START)
    goal = find_cell(grid, EXIT) 

    stack = LinkedStack()
    visited = {start} 
    stack.push(start)
    if on_step is not None: 
        on_step(start)
    max_size = 1

    while not stack.is_empty(): 
        r, c = stack.peek()
        if (r, c) == goal: 
            return SolveResult(stack.to_list(), len(visited), max_size)

        for dr, dc in DIRECTIONS: 
            nr, nc = r + dr, c + dc
            if (0 <= nr < height and 0 <= nc < width 
                    and grid[nr][nc] != WALL
                    and (nr, nc) not in visited):
                visited.add((nr, nc))
                stack.push((nr, nc))
                max_size = max(max_size, stack.size())
                if on_step is not None:
                    on_step((nr, nc))
                break
        else: 
            #The loop ran to the end without 'break' so no neighbor was pushed
            #so this cell is a dead end. Back up one step 
            stack.pop()

    return SolveResult(None, len(visited), max_size)

def solve_bfs(grid, on_step=None): 
    #breadth-first search with a LinkedQueue which finds the shortes path
    #How it works: 
    #cells leabe the queue in waves of equal distance from S (all the 0s, 
    #then all the 1s then the 2s,...) so the first time E is dequeued it was reached
    #by the fewest moves
    #Parents maps each discovered cell to the cell it was discovered
    #from (S maps to None) A cell is discovered when it is ENQUEUED
    #so it can enter the queue at most once. 

    height, width = len(grid), len(grid[0])
    start = find_cell(grid, START) 
    goal = find_cell(grid, EXIT)

    queue = LinkedQueue()
    parents = {start: None} 
    max_size = 1 
    queue.enqueue(start)
    if on_step is not None: 
        on_step(start)

    while not queue.is_empty(): 
        cell = queue.dequeue()
        if cell == goal: 
            return SolveResult(_rebuild_path(parents, goal), 
                               len (parents), max_size)

        r, c = cell 
        for dr, dc in DIRECTIONS: 
            nr, nc = r + dr , c + dc
            neighbor = (nr, nc) 
            if (0 <= nr < height and 0<= nc < width
                    and grid[nr][nc] != WALL
                    and neighbor not in parents): 
                parents[neighbor] = cell
                queue.enqueue(neighbor)
                max_size = max(max_size, queue.size())
                if on_step is not None:
                    on_step(neighbor)
    return SolveResult(None, len(parents), max_size)

def _rebuild_path(parents, goal): 
    #follows parents from goal back to the start
    #walking back producesm exit-first order, so each cell is pushed on a LinkedStack
    #start ends up on top popping Everything then yoelds start first, exit last
    
    stack = LinkedStack()
    cell = goal 
    while cell is not None: 
        stack.push(cell)
        cell = parents[cell]

    path = []
    while not stack.is_empty(): 
        path.append(stack.pop())
    return path 

                
