#Command line interface: solve a maze file with DFS, BFS,  or both

import argparse
import sys

from mazesolver.maze import MazeError, load_maze, render
from mazesolver.solver import solve_bfs, solve_dfs

#algo choice (header title, solver, what holds the frontier)
ALGORITHMS = { 
    "dfs": ("DFS (stack)", solve_dfs, "stack"), 
    "bfs": ("BFS (queue)", solve_bfs, "queue"), 

}

def format_result(title, grid, result, container): 
    #Returns one solver's report as a text (no printing)

    if result.path is None: 
        outcome = "No path exists"
    else: 
        outcome = f"Path found: {result.moves} moves"
    return "\n".join([f"==={title}===", 
                      render(grid, result.path), 
                      outcome, 
                      f"Cells explored {result.explored}", 
                      f"Max {container} size: {result.max_size}", 
                      ])

def build_parser(): 
    parser = argparse.ArgumentParser(
        prog="python -m mazesolver", 
        description = "SOlve a text mae with depth-first and/or"
                        "breadth-first search")
    parser.add_argument("maze_file",
                         help = "Path to a maze .txt file") 
    parser.add_argument("--algo", 
                        choices=("dfs", "bfs", "both"), 
                        default = "both", help = "which solver(s) to run (default: both)")
    return parser

def main(argv=None):
    #Runs the CLI and returns an exit code. 
    # argv = None means sysargv[1:]
    args = build_parser().parse_args(argv)
    try: 
        grid = load_maze(args.maze_file)
    except(MazeError, OSError, UnicodeDecodeError) as e: 
        #MazeError: bad maze text
        #OSError: missing file, a directory, no permission 
        #UnicodeError: File is not UTF-8 text. 
        print(f"Error: {e}", file = sys.stderr)
        return 1 
    names = ("dfs", "bfs") if args.algo == "both" else (args.algo,)
    blocks = []
    for name in names: 
        title, solver, container = ALGORITHMS[name]
        blocks.append(format_result(title, grid, solver(grid), container))

    print("\n\n".join(blocks))
    return 0 
