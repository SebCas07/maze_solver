#Command line interface: solve a maze file with DFS, BFS,  or both

import argparse
import sys
import os
import time

from mazesolver.maze import MazeError, load_maze, render, render_frame

#erase the screen, cursor to top left
CLEAR_SCREEN = "\033[2J\033[H"
#cursor to top left 
CURSOR_HOME = "\033[H"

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

def make_animator(grid, delay): 
    #Returns an on_step callback that draws each search step. 
    explored = set()

    def on_step(cell): 
        explored.add(cell)
        print(CURSOR_HOME, end="")
        print(render_frame(grid, explored, cell), flush = True) 
        time.sleep(delay)

    return on_step

def non_negative_float(text): 
    #argparse type for --delay: a number of seconds, 0 or more 
    try: 
        value = float(text)
    except ValueError: 
        raise argparse.ArgumentTypeError(f"not a number: {text!r}")
    if value < 0: 
        raise argparse.ArgumentTypeError("must be 0 or more")
    return value

def build_parser(): 
    parser = argparse.ArgumentParser(
        prog="python -m mazesolver", 
        description = "SOlve a text mae with depth-first and/or"
                        "breadth-first search")
    parser.add_argument("maze_file",
                         help = "Path to a maze .txt file") 
    parser.add_argument("--algo", 
                        choices=("dfs", "bfs", "both"), 
                        default = "both", help = "which solver(s) to run (default: both)"
                        )
    parser.add_argument("--animate", action = "store_true", 
                        help = "draw the search step by step in the terminal")
    parser.add_argument("--delay", type = non_negative_float, default=0.05,
                        help = "seconds between anumation frames" 
                                "(default: 0.05; only used with --animate)")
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
        if args.animate: 
            print(CLEAR_SCREEN, end = "")
        on_step = make_animator(grid, args.delay) if args.animate else None
        blocks.append(
            format_result(
                title,
                grid,
                solver(grid, on_step=on_step),
                container,
            )
        )

    print("\n\n".join(blocks))
    return 0 
