#context: 
# a maze is a reactangle of these four characters: 
# '#' is a wall 
# ' ' open square / open space
# 'S' start (only one way to start)
# 'E' exit (only one way to exit) 

#row and column numbers in error messages start at 1, matching 
#what the text editor shows, so someone can jump to the bad spot

WALL = "#" 
OPEN = " " 
START = "S" 
EXIT = "E" 

#frozenset allows for no duplicates and is fixed compared to a SET
VALID_CHARS = frozenset({WALL, OPEN, START, EXIT}) 

class MazeError(ValueError): 
    #raised when a maze text is not a valid maze
    pass

def parse_maze(text): 

    #type check
    if not isinstance(text, str): 
        raise TypeError(f"maze text must be a str") 

    #Normalize Windows line endings 
    text = text.replace("\r\n", "\n")

    #Split then drop empty lines at the end only 
    rows = text.split("\n")
    while rows and rows[-1] == "": 
        rows.pop()

    #ANything left
    if not rows: 
        raise MazeError("maze is empty")

    width = len(rows[0])
    start_count = 0 
    exit_count = 0 

    for r, row in enumerate(rows, start = 1): 
        #rectangular
        if len(row) != width: 
            raise MazeError(
                f"row {r} has length {len(row)}, but row 1 has length {width}"

            )
        # only four allowed characters
        for c, ch in enumerate(row, start = 1): 
            if ch not in VALID_CHARS: 
                raise MazeError( 
                    f"invalid character {ch!r} at row {r}, column {c}"

                )
            if ch == START: 
                start_count += 1
            elif ch == EXIT: 
                exit_count += 1 

    # exactly one start and one exit 
    if start_count != 1: 
        raise MazeError(f"maze must have exactly one 'S', found {start_count}") 
    if exit_count != 1: 
        raise MazeError(f"maze must have exactly one 'E', found {exit_count}")
    return rows

def find_cell(grid, ch): 
    #Returns (row, col) of the first cell containing ch, or None
    # 'first' means scanning rows top to bottom, and each row left to right
    # Positions are 0-based so they index the grid directly 
    for r, row in enumerate(grid): 
        c = row.find(ch)
        if c != -1: 
            return (r, c)
    return None

def render(grid, path): 
    #Return the mae as one string with '*' marking the path 
    #Only open cells ('') on the path become '*'; 'S', 'E' and walls are left as they are
    #If path is None (no slolution) The maze comes back unchanged
    #Rows are joined with '\\n' (no trailing newline)
    #The grid itself is not modified 

    rows = [list(row) for row in grid]
    if path is not None: 
        for r, c in path: 
            if rows[r][c] == OPEN: 
                rows[r][c] = "*"
    return "\n".join("".join(row) for row in rows)

def render_frame(grid, explored, current): 
    #Returns the animation frame as text

    rows = [list(row) for row in grid] 
    for r, c in explored: 
        if rows [r][c] == OPEN: 
            rows[r][c] = "*"
    if current is not None: 
        r, c = current
        if grid[r][c] == OPEN:
            rows[r][c] = "@"
    return "\n".join("".join(row) for row in rows)

def load_maze(filename):
    #This reads a maze file and returns the what parse_maze() has 
    with open(filename, encoding = "utf-8") as f: 
        return parse_maze(f.read())
    

