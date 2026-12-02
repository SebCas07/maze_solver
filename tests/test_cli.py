import contextlib
import io
import os
import tempfile
import unittest

from mazesolver.cli import main


class CliTests(unittest.TestCase):
    def setUp(self):
        self.maze_directory = os.path.join(
            os.path.dirname(os.path.dirname(__file__)),
            "mazes",
        )
        self.example_path = os.path.join(self.maze_directory, "example.txt")
        self.open_room_path = os.path.join(self.maze_directory, "open_room.txt")
        self.unsolvable_path = os.path.join(self.maze_directory, "unsolvable.txt")

    def run_main(self, argv):
        stdout = io.StringIO()
        stderr = io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            code = main(argv)
        return code, stdout.getvalue(), stderr.getvalue()

    def test_dfs_example_prints_12_moves(self):
        code, stdout, stderr = self.run_main(
            [self.example_path, "--algo", "dfs"]
        )

        self.assertEqual(code, 0)
        self.assertEqual(stderr, "")
        self.assertIn("DFS (stack)", stdout)
        self.assertIn("Path found: 12 moves", stdout)

    def test_both_example_prints_both_sections(self):
        code, stdout, stderr = self.run_main(
            [self.example_path, "--algo", "both"]
        )

        self.assertEqual(code, 0)
        self.assertEqual(stderr, "")
        self.assertIn("DFS (stack)", stdout)
        self.assertIn("BFS (queue)", stdout)

    def test_open_room_dfs_and_bfs_move_counts(self):
        code, stdout, stderr = self.run_main(
            [self.open_room_path, "--algo", "both"]
        )

        dfs_section, bfs_section = stdout.split("===BFS (queue)===", 1)
        self.assertEqual(code, 0)
        self.assertEqual(stderr, "")
        self.assertIn("Path found: 12 moves", dfs_section)
        self.assertIn("Path found: 4 moves", bfs_section)

    def test_animation_runs_with_zero_delay(self):
        code, stdout, stderr = self.run_main(
            [self.example_path, "--algo", "dfs", "--animate", "--delay", "0"]
        )

        self.assertEqual(code, 0)
        self.assertEqual(stderr, "")
        self.assertIn("Path found: 12 moves", stdout)
        self.assertIn("@", stdout)

    def test_unsolvable_prints_no_path(self):
        code, stdout, stderr = self.run_main(
            [self.unsolvable_path, "--algo", "both"]
        )

        self.assertEqual(code, 0)
        self.assertEqual(stderr, "")
        self.assertIn("No path exists", stdout)

    def test_nonexistent_file_returns_one_and_names_file(self):
        missing_path = os.path.join(self.maze_directory, "missing.txt")

        code, stdout, stderr = self.run_main(
            [missing_path, "--algo", "dfs"]
        )

        self.assertEqual(code, 1)
        self.assertEqual(stdout, "")
        self.assertIn(os.path.basename(missing_path), stderr)

    def test_bad_character_returns_one_and_names_problem(self):
        with tempfile.TemporaryDirectory() as directory:
            bad_maze = os.path.join(directory, "bad.txt")
            with open(bad_maze, "w", encoding="utf-8") as maze_file:
                maze_file.write("S#X\n")

            code, stdout, stderr = self.run_main(
                [bad_maze, "--algo", "dfs"]
            )

        self.assertEqual(code, 1)
        self.assertEqual(stdout, "")
        self.assertIn("invalid character 'X'", stderr)

    def test_invalid_algorithm_exits_with_code_two(self):
        with self.assertRaises(SystemExit) as context:
            self.run_main([self.example_path, "--algo", "xyz"])

        self.assertEqual(context.exception.code, 2)

    def test_no_arguments_exits_with_code_two(self):
        with self.assertRaises(SystemExit) as context:
            self.run_main([])

        self.assertEqual(context.exception.code, 2)


if __name__ == "__main__":
    unittest.main()