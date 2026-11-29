Prompt 1: 
    AI was used in this prompt to inspect the existing stack implementation, create the
    `structures/stack.py` package and unittest coverage, preserve root-module compatibility,
    and update this documentation.

    Prompt Given: 
        """
        Task: Tests to write

        in the file: tests/test_stack.py, use unittest 

        Normal behavior:
        A new stack is empty and has size 0.
        Pushing 1, 2, 3 then popping three times returns 3, 2, 1.
        peek() returns the top and leaves the size unchanged.
        size() and is_empty() stay right through mixed pushes and pops.
        to_list() is bottom to top and does not change the stack.

        Boundary cases:
        pop() and peek() on an empty stack raise EmptyStackError.
        Push after the stack was emptied works.
        A stack can hold None as an item.
        100,000 pushes then 100,000 pops come out in reverse order.

        Create the follwoing folder: structures and have stack.py be inside there, it should look like structures/stack.py
        Update maze_solver/AI_USAGE.md with how AI is being used in this current prompt

        DO NOT COMMIT ANYTHING!
        """

Prompt 2:
    AI was used in this prompt to inspect `maze.py` and the existing unittest conventions,
    create `tests/test_maze.py` covering valid parsing and each maze validation error rule,
    and update this AI usage record.

    Prompt Given: 
        """
        Task: Create tests for maze

        Create the following file: 
        tests/test_maze.py

        this will cover each error rule, like the stack tests

        Update AI_USAGE.md

        DO NOT COMMIT!
        """

Prompt 3:

    AI was used in this prompt to inspect `structures/linked_queue.py` and existing
    unittest conventions, create `tests/test_linked_queue.py` with the last-item dequeue and
    re-enqueue regression test first, and document the work in this file.

    Prompt Given: 
        """
        Task: Write tests in test_linked_queue.py

        in maze_solver/tests/test_linked_queue.py 

        write the **dequeue the last item, then enqueue again** test first. It should fail until your `dequeue` resets `_tail` to `None`.

        Update AI_USAGE.md 

        DO NOT COMMIT!
        """

Prompt 4:

    AI was used in this prompt to inspect the maze package and fixture files, add
    `tests/test_solver.py` with a reusable valid-path assertion and solver behavior cases,
    and update this AI usage record.
    
    Prompt Given: 
        """
        Task: Write tests for tests/test_solver.py

        in file: 
        tests/test.solver.py 

        starting with a helper `assert_valid_path(grid, path)`. It should check that the path starts on `S`, ends on `E`, moves one step at a time, and never touches a `#`. Then add these tests:

        - `example.txt` gives a valid path with 12 moves
        - `open_room.txt` gives a valid path with 12 moves
        - `unsolvable.txt` returns no path and finishes
        - `SE` (start next to exit) gives 1 move
        - a maze with a loop doesn't make the solver circle forever

        update AI_usage.md

        Do not commit !
        """

Prompt 5:
    AI was used in this prompt to update `tests/test_solver.py` for BFS and DFS comparisons,
    including shortest-path move counts, explored-cell invariants, the sealed ring, and sample
    maze comparisons. It also inspected the solver implementation and wired the missing queue
    import needed to run BFS.

    Prompt Given: 
        """
        Task: Create/Run test

        In the same file: 
        tests/test_solver.py
        add and test reusing assert_valid_path: 
        - `example.txt`: valid path, 12 moves.
        - `open_room.txt`: valid path with **4 moves**. This is the test that shows BFS beats DFS, since DFS takes 12.
        - `unsolvable.txt`: `path` is `None`, and `bfs.explored == dfs.explored`. Both solvers should explore the same reachable region.
        - `SE`: 1 move.
        - The sealed ring from earlier: no path, `explored == 14`.
        - A comparison test: on each sample maze, `bfs.moves <= dfs.moves`.
        """
