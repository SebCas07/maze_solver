import os
import unittest

from mazesolver.maze import load_maze, parse_maze
from mazesolver.solver import solve_bfs, solve_dfs


def assert_valid_path(test_case, grid, path):
    test_case.assertIsNotNone(path)
    test_case.assertGreaterEqual(len(path), 1)

    start = None
    exit_position = None
    for row_index, row in enumerate(grid):
        for column_index, cell in enumerate(row):
            if cell == "S":
                start = (row_index, column_index)
            elif cell == "E":
                exit_position = (row_index, column_index)

    test_case.assertEqual(path[0], start)
    test_case.assertEqual(path[-1], exit_position)

    for position in path:
        test_case.assertNotEqual(grid[position[0]][position[1]], "#")

    for previous, current in zip(path, path[1:]):
        test_case.assertEqual(
            abs(previous[0] - current[0]) + abs(previous[1] - current[1]),
            1,
        )


class SolverTests(unittest.TestCase):
    def setUp(self):
        self.maze_directory = os.path.join(
            os.path.dirname(os.path.dirname(__file__)),
            "mazes",
        )

    def test_example_txt_gives_valid_path_with_12_moves(self):
        grid = load_maze(os.path.join(self.maze_directory, "example.txt"))

        result = solve_bfs(grid)
        path = result.path

        assert_valid_path(self, grid, path)
        self.assertEqual(len(path) - 1, 12)

    def test_open_room_txt_gives_valid_path_with_4_moves(self):
        filename = os.path.join(self.maze_directory, "open_room.txt")
        with open(filename, encoding="utf-8") as maze_file:
            lines = [
                line.strip().replace("*", " ")
                for line in maze_file
                if not line.startswith("#DFS PATH:")
            ]
        grid = parse_maze("\n".join(lines))

        result = solve_bfs(grid)
        path = result.path

        assert_valid_path(self, grid, path)
        self.assertEqual(len(path) - 1, 4)

    def test_unsolvable_txt_returns_no_path_and_equal_exploration(self):
        grid = load_maze(os.path.join(self.maze_directory, "unsolvable.txt"))

        bfs = solve_bfs(grid)
        dfs = solve_dfs(grid)

        self.assertIsNone(bfs.path)
        self.assertIsNone(dfs.path)
        self.assertEqual(bfs.explored, dfs.explored)

    def test_start_next_to_exit_gives_one_move(self):
        grid = parse_maze("SE")

        result = solve_bfs(grid)
        path = result.path

        assert_valid_path(self, grid, path)
        self.assertEqual(len(path) - 1, 1)

    def test_sealed_ring_returns_no_path_with_14_explored(self):
        grid = parse_maze(
            "########\n"
            "#S     #\n"
            "# #### #\n"
            "#      #\n"
            "########\n"
            "#E######\n"
            "########"
        )
        bfs = solve_bfs(grid)
        dfs = solve_dfs(grid)

        self.assertIsNone(bfs.path)
        self.assertIsNone(dfs.path)
        self.assertEqual(bfs.explored, 14)
        self.assertEqual(dfs.explored, 14)

    def test_bfs_moves_is_never_greater_than_dfs_on_sample_mazes(self):
        filenames = (
            "example.txt",
            "open_room.txt",
            "unsolvable.txt",
            "deadends.txt",
        )

        for filename in filenames:
            with self.subTest(filename=filename):
                grid = load_maze(os.path.join(self.maze_directory, filename))
                bfs = solve_bfs(grid)
                dfs = solve_dfs(grid)

                if bfs.path is None:
                    self.assertIsNone(dfs.path)
                else:
                    self.assertIsNotNone(dfs.path)
                    self.assertLessEqual(bfs.moves, dfs.moves)

    def test_solver_callback_receives_start_cell_first(self):
        grid = parse_maze("SE")

        for solve in (solve_bfs, solve_dfs):
            with self.subTest(solver=solve.__name__):
                visited = []
                solve(grid, on_step=visited.append)

                self.assertEqual(visited[0], (0, 0))

    def test_solver_result_is_unchanged_with_callback(self):
        grid = parse_maze("#####\n#S E#\n#####")

        for solve in (solve_bfs, solve_dfs):
            with self.subTest(solver=solve.__name__):
                result_without_callback = solve(grid)
                callback_cells = []
                result_with_callback = solve(grid, on_step=callback_cells.append)

                self.assertEqual(result_with_callback.path, result_without_callback.path)
                self.assertEqual(
                    result_with_callback.explored,
                    result_without_callback.explored,
                )
                self.assertEqual(
                    result_with_callback.max_size,
                    result_without_callback.max_size,
                )


if __name__ == "__main__":
    unittest.main()
