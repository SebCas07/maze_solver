import os
import tempfile
import unittest

from mazesolver.maze import MazeError, load_maze, parse_maze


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


if __name__ == "__main__":
    unittest.main()