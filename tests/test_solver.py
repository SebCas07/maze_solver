import os
import unittest

from mazesolver.maze import load_maze, parse_maze
from mazesolver.solver import solve_dfs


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

        result = solve_dfs(grid)
        path = result.path

        assert_valid_path(self, grid, path)
        self.assertEqual(len(path) - 1, 12)

    def test_open_room_txt_gives_valid_path_with_12_moves(self):
        filename = os.path.join(self.maze_directory, "open_room.txt")
        with open(filename, encoding="utf-8") as maze_file:
            lines = [
                line.strip().replace("*", " ")
                for line in maze_file
                if not line.startswith("#DFS PATH:")
            ]
        grid = parse_maze("\n".join(lines))

        result = solve_dfs(grid)
        path = result.path

        assert_valid_path(self, grid, path)
        self.assertEqual(len(path) - 1, 12)

    def test_unsolvable_txt_returns_no_path(self):
        grid = load_maze(os.path.join(self.maze_directory, "unsolvable.txt"))

        result = solve_dfs(grid)
        path = result.path

        self.assertIsNone(path)

    def test_start_next_to_exit_gives_one_move(self):
        grid = parse_maze("SE")

        result = solve_dfs(grid)
        path = result.path

        assert_valid_path(self, grid, path)
        self.assertEqual(len(path) - 1, 1)

    def test_maze_with_loop_finishes_without_circling(self):
        grid = parse_maze(
            "########\n"
            "#S     #\n"
            "# #### #\n"
            "#      #\n"
            "########\n"
            "#E######\n"
            "########"
        )
        result = solve_dfs(grid)
        self.assertIsNone(result.path)
        self.assertEqual(result.explored, 14)


if __name__ == "__main__":
    unittest.main()
