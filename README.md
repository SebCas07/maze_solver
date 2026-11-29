# MAZE SOLVER: Stacks and Queues in Practice By Sebastian Castro

## Overview

This program reads a text maze from a file and finsd a route frmo the start `S` to the exit `E`, printing the maze with the route drawin in `*`. It is meant for students learning data structures (and anyone curious about search) because it shows, side by side, how the same maze is solved differently depending on the structure behind the search. 

Depth-first search (DFS) uses a **stack**: it follows one corridor as deep as it can and backs up only on dead ends, so it finds *a* path. Breadth-first search (BFS) uses a **queue**: it explores in waves of equal distance from `S`, so the first time it reaches `E` is by the **fewest moves**. 

## Setup 

-**Python:** any recent Python 3 (developed and tested on Python 3.13) 
-**Dependencies:** none. Only the standard library (`argparse`, `unittest`). 
-**Get the code:**

```
git clone https://github.com/SebCas07/maze_solver.git
cd maze_solver
```

All commands below are run from the project folder (the one that contains `mazesolver/`).

## Usage

```
python -m mazesolver MAZE_FILE [--algo {dfs, bfs, both}]
```
`--algo` defaults to `both`. Exit codes: `0` = solved (imcluding "no path exists"), `1` = the maze file could not be read or is not a valid maze (a one-line `Error: ...` goes to stderr), `2` = bad command-line arguments. 

### Both algorithms on the open room 

```
python -m mazesolver mazes/open_room.txt --algo both
```

Output: 

```
=== DFS (stack) ===
#######
#S   E#
#*   *#
#*   *#
#*   *#
#*****#
#######
Path found: 12 moves
Cells explored: 13
Max stack size: 13
 
=== BFS (queue) ===
#######
#S***E#
#     #
#     #
#     #
#     #
#######
Path found: 4 moves
Cells explored: 19
Max queue size: 5
```

### DFS only 

```
python -m mazesolver mazes/open_room.txt --algo dfs
```

Output: 

```
=== DFS (stack) ===
#######
#S   E#
#*   *#
#*   *#
#*   *#
#*****#
#######
Path found: 12 moves
Cells explored: 13
Max stack size: 13
```

### An unsolvable maze

```
python -m mazesolver mazes/unsolvable.txt
```

<!-- TODO: paste the real output here once mazes/unsolvable.txt is in the repo. -->
Each algorithm prints the maze unchanged (no `*`), then `No path exists`, its `Cells explored` and its `Max stack size` / `Max queue size`. The program exits with code `0`, because "no path" is a valid answer, not an error 

### Maze file format
A rectangle of four character: `#` wall, space = open, `S` start (exactly one), `E` exit (exactly one). Moves go up, down, left and right. Invalid files are rejected with the row and column of the problem, e.g. `Error: invalid character `x` at row 3, column 2`

## Project structure
```
structures/
    linked_stack.py      LinkedStack, EmptyStackError
    linked_queue.py      LinkedQueue, EmptyQueueError
mazesolver/
    maze.py              parse_maze, load_maze, find_cell, render, MazeError
    solvers.py           solve_dfs, solve_bfs, SolveResult, DIRECTIONS
    cli.py               main, format_result (argparse front end)
    __main__.py          makes `python -m mazesolver` work
tests/
    test_stack.py  test_linked_queue.py  test_maze.py
    test_solvers.py  test_cli.py
mazes/
    open_room.txt  (example.txt, unsolvable.txt)
```

the code is split so that each layer depends onlu on the one below it: the general-purpose data structures in `structures/` know nothing about mazes, the maze logic in `mazesolver/` knows nothing about the command line except in `cli.py`, and each part can be tested on its own. 

## DAta strcutures and why I chose Item 

### LnikedStack (DFS, and rebuilding the BFS path) 

-**Stores:** `(row, col)` cells in nodes linked from the top down (`_top`, each node's `below`). 
-**Why it fits:** DFS needs last-in, first-out. The stack holds exactly the trail from `S` to the current cell, so when `E` reaches the top, the stack (bottom to top) *is* the path. The stack also **reverses the BFS path**: BFS follows parent links from `E` back to `S`, which is backwards; pushing each cell and then popping them all gives the path start first. 
-**Considered instead:** a Python `list` with `append`/`pop` (also fast at the end), but the project requires implementing the ADT, and a linked stack never has to resize and copy an array. 

### LinkedQueue (BFS) 
-**Stores:** cells in nodes linkd from front to back (`_head`, `_tail`, each node's `next`). 
-**Why it fits:** BFS needs first-in, first-out so that cells leave in waves of equal distacne from `S`. Keeping nboth `_head` and `_tail` makes `enqueue` and `dequeue` O(1). 
-**considered instead:** a Python `list` with `list.pop(0)`. Removing the front item **shifts every remianing item left, O(n) per dequeue**. Measured: emptying 50,000 items took 0.18 s with `list.pop(0)` vs 0.005 s with `dequeue`; at 100,000 items it was 0.74 s vs 0.010 s , so the list gre about 4x when the data doubles, while the linked queue grew 2x.

### Dictionary `parents` (BFS) and set `visited` (DFS)

-**Stores:** `parents` maps each discovered cell to the cell it was discovered from (`S` maps to `None`). DFS only needs to know *whether* a cell was seen, so it uses a `set`. 
-**Why it fits:** "have I seen this cell?" is asked for every neighbor of every cell. A dictionary or a set answer in O(1) on average (hashing). `parents` also records the route, so the path can be rebuilt without a second search. 
-**Considered instead:** a list of visited cells. **`cell in some_list` checks items one by one, O(n) per visited check**, which would make the search O(V^2) overall. A 2-d grid of booleans would also be O(1), but it needs a seperate strucuture to remember parents. 

These sets and dictionaries hold *positions* for bookkeeping. The stack's and queue's items live only in their nodes; no `list`, `deque`, or `dict` stores them. 

## Invariants 

-**LinkedStack:** `_size` always equals the number of nodes in the chain, `_top` is `None` exactly when the size is 0, and only `push` and `pop` change the chain. 
-**LinkedQueue:** `_size` equals the number of nodes; `_head` is `None` exactly when `_tail` is `None` exactly when the size is 0; when the queue is not empty, `_tail.next` is `None`; only `enqueue` and `dequeue` change the chain. (The unit tests include the case that breaks most linked queues: dequeue the last item, then enqueue again, which requires `dequeue` to reset `_tail` to `None`.)
-**BFS `parents`:** every key is a discovered cell; `parents[S]` is `None`; following `parents` from any key leads back to `S`. A cell is added when it is **enqueue**, so it enter the queue at most once. 
-**DFS `visited`:** a cell is addede when it is **pushed**, so it is pushed at most once and the search always ends, even in mazes with loops. 

## Complexity 

V = number of open cells, R * C = grid size, L = number of cells on the path, n = items in the stack or queue 

| Operation | Time | How I checked |
|---|---|---|
| `LinkedStack.push`, `pop`, `peek`, `is_empty`, `size` | O(1) | No loops in the code; `size` returns the stored `_size` |
| `LinkedStack.to_list` | O(n) | One walk down the chain, writing into a pre-sized list |
| `LinkedQueue.enqueue`, `dequeue`, `peek`, `is_empty`, `size` | O(1) | No loops in the code; measured `dequeue` scaling linearly over n items (above) |
| `LinkedQueue.to_list` | O(n) | One walk from `_head` to `_tail` |
| `parents` / `visited` lookup and insert | O(1) average | Python dict/set (hash table) |
| `parse_maze`, `find_cell` | O(R·C) | Each character is examined at most once |
| `render` | O(R·C + L) | Copies the grid once, then visits each path cell once |
| `solve_dfs` | O(R·C) time, O(V) space | `find_cell` is O(R·C); each cell is pushed at most once and, while on top, scans at most 4 neighbors per visit (counted: pushes ≤ V on 50×50 to 200×200 rooms) |
| `solve_bfs` | O(R·C) time, O(V) space | Each cell is enqueued at most once (counted: enqueues ≤ V, e.g. 40,000 for a 200×200 room) and checks 4 neighbors |
| BFS path rebuild | O(L) | Counted: exactly moves + 1 pushes |

## Testing 

```
python -m unittest
```

There are **61 tests** in `tests/`. 57 run on a fresh checkout; the other 4 are skipped with the message `mazes/<name> not added yet` until `mazes/example.txt` and `mazes/unsolvable.txt` are present, and then they run automatically. 

-**Normal cases:** stack LIFO order and queue FIFO order; `peek` leaving the strucuture unchanged; `size`/`is_empty` through mixed operations; `to_list` order; DFS and BFS path checked by a helper that confirms the path starts on `S`, ends on `E`, moves one step at a time and never touches a wall; exact rendered output; every `--algo` choice. 
-**Boundary cases:** popping/peeking/dequeuing an empty structure; reusing a structure after empyting it (including the queue's `_tail` reset); `None` stored as an item; 100,000-item stack and queue runs; `S` right next to `E`; mazes with loops (the solver must not circle forever); mazes where `E` is unreachable
-**Invalid input:** non-string input, empty files, ragged rows, invalid characters (with row and column), wrong numbers of `S`/`E`, Windows `\r\n` line endings, missing files, a direcrtory passed as the file, non-UTF-8 files and an invalid `--algo` value. The CLI tests also check that erros go to stderr with exit code 1 and never show a traceback, including two tests that run `python -m mazesolver` as a real process. 

## Limits

-**DFS finds a path, but not neccessarily the shortet.** On the open room it takes 12 moves where 4 are enough, because it alawys tried *down* first. BFS always finds a shortest path. 
-Moves are only up, down, left and right (no diagonals), and every move costs the same. 
-The whole maze is read into memoru, and only the four characters `#`, space, `S`, and `E` are allowed

## AI usage

See [`AI_USAGE.md`](AI_USAGE.md) for how AI tools were used in this project. 