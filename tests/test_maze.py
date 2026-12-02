import os
import tempfile
import unittest

from mazesolver.maze import MazeError, load_maze, parse_maze, render, render_frame
from mazesolver.solver import solve_bfs


class MazeTests(unittest.TestCase):
    def test_valid_maze_is_parsed_as_rows(self):
        text = "#####\n#S  #\n#  E#\n#####"

        self.assertEqual(
            parse_maze(text),
            ["#####", "#S  #", "#  E#", "#####"],
        )

    def test_windows_line_endings_are_normalized(self):
        self.assertEqual(
            parse_maze("S#\r\nE \r\n"),
            ["S#", "E "],
        )

    def test_trailing_empty_lines_are_ignored(self):
        self.assertEqual(parse_maze("SE\n\n"), ["SE"])

    def test_load_maze_reads_utf8_file(self):
        handle, filename = tempfile.mkstemp()
        os.close(handle)
        try:
            with open(filename, "w", encoding="utf-8") as maze_file:
                maze_file.write("#S#\n#E#")

            self.assertEqual(load_maze(filename), ["#S#", "#E#"])
        finally:
            os.remove(filename)

    def test_non_string_text_raises_type_error(self):
        with self.assertRaisesRegex(TypeError, "maze text must be a str"):
            parse_maze(["S", "E"])

    def test_empty_maze_raises_maze_error(self):
        with self.assertRaisesRegex(MazeError, "maze is empty"):
            parse_maze("")

    def test_rectangular_error_reports_row_and_lengths(self):
        with self.assertRaisesRegex(
            MazeError,
            r"row 2 has length 2, but row 1 has length 3",
        ):
            parse_maze("S##\nE#")

    def test_invalid_character_error_reports_location(self):
        with self.assertRaisesRegex(
            MazeError,
            r"invalid character 'X' at row 2, column 2",
        ):
            parse_maze("S#\n#X")

    def test_missing_start_raises_maze_error(self):
        with self.assertRaisesRegex(
            MazeError,
            r"maze must have exactly one 'S', found 0",
        ):
            parse_maze("#E#")

    def test_multiple_starts_raise_maze_error(self):
        with self.assertRaisesRegex(
            MazeError,
            r"maze must have exactly one 'S', found 2",
        ):
            parse_maze("SE\n S")

    def test_missing_exit_raises_maze_error(self):
        with self.assertRaisesRegex(
            MazeError,
            r"maze must have exactly one 'E', found 0",
        ):
            parse_maze("S##")

    def test_multiple_exits_raise_maze_error(self):
        with self.assertRaisesRegex(
            MazeError,
            r"maze must have exactly one 'E', found 2",
        ):
            parse_maze("SEE")

    def test_example_maze_solver_path_produces_expected_picture(self):
        filename = os.path.join(
            os.path.dirname(os.path.dirname(__file__)),
            "mazes",
            "example.txt",
        )
        grid = load_maze(filename)

        path = solve_bfs(grid).path
        picture = render(grid, path)

        self.assertEqual(
            picture,
            "#########\n"
            "#S**#***#\n"
            "# #*#*#*#\n"
            "# #***#E#\n"
            "#########",
        )

    def test_none_path_returns_maze_unchanged(self):
        grid = ["S#", "#E"]

        self.assertEqual(render(grid, None), "S#\n#E")

    def test_render_never_overwrites_start_or_exit(self):
        grid = ["S ", "#E"]
        path = [(0, 0), (0, 1), (1, 1)]

        self.assertEqual(render(grid, path), "S*\n#E")

    def test_adjacent_start_and_exit_render_nothing_extra(self):
        grid = parse_maze("SE")

        self.assertEqual(render(grid, [(0, 0), (0, 1)]), "SE")

    def test_render_frame_on_tiny_maze(self):
        grid = ["#####", "#S E#", "#####"]

        frame = render_frame(grid, {(1, 1), (1, 2)}, (1, 2))

        self.assertEqual(frame, "#####\n#S@E#\n#####")


if __name__ == "__main__":
    unittest.main()