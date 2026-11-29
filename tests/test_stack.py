import unittest

from structures.stack import EmptyStackError, LinkedStack


class StackTests(unittest.TestCase):
    def test_new_stack_is_empty(self):
        stack = LinkedStack()

        self.assertTrue(stack.is_empty())
        self.assertEqual(stack.size(), 0)

    def test_push_and_pop_follow_lifo_order(self):
        stack = LinkedStack()
        for item in (1, 2, 3):
            stack.push(item)

        self.assertEqual([stack.pop(), stack.pop(), stack.pop()], [3, 2, 1])

    def test_peek_returns_top_without_changing_size(self):
        stack = LinkedStack()
        stack.push("bottom")
        stack.push("top")

        self.assertEqual(stack.peek(), "top")
        self.assertEqual(stack.size(), 2)
        self.assertEqual(stack.to_list(), ["bottom", "top"])

    def test_size_and_is_empty_through_mixed_operations(self):
        stack = LinkedStack()
        stack.push(1)
        stack.push(2)

        self.assertEqual(stack.size(), 2)
        self.assertFalse(stack.is_empty())
        self.assertEqual(stack.pop(), 2)

        stack.push(3)
        self.assertEqual(stack.size(), 2)
        self.assertFalse(stack.is_empty())

        self.assertEqual(stack.pop(), 3)
        self.assertEqual(stack.pop(), 1)
        self.assertEqual(stack.size(), 0)
        self.assertTrue(stack.is_empty())

    def test_to_list_is_bottom_to_top_without_mutation(self):
        stack = LinkedStack()
        stack.push(1)
        stack.push(2)
        stack.push(3)

        self.assertEqual(stack.to_list(), [1, 2, 3])
        self.assertEqual(stack.size(), 3)
        self.assertEqual(stack.peek(), 3)

    def test_pop_and_peek_raise_on_empty_stack(self):
        stack = LinkedStack()

        with self.assertRaises(EmptyStackError):
            stack.pop()
        with self.assertRaises(EmptyStackError):
            stack.peek()

    def test_push_after_stack_is_empty(self):
        stack = LinkedStack()
        stack.push("old")
        stack.pop()

        stack.push("new")
        self.assertEqual(stack.peek(), "new")
        self.assertEqual(stack.size(), 1)

    def test_stack_can_hold_none(self):
        stack = LinkedStack()
        stack.push(None)

        self.assertFalse(stack.is_empty())
        self.assertIsNone(stack.peek())
        self.assertIsNone(stack.pop())

    def test_large_stack(self):
        stack = LinkedStack()
        for item in range(100_000):
            stack.push(item)

        self.assertEqual(stack.size(), 100_000)
        for expected in range(99_999, -1, -1):
            self.assertEqual(stack.pop(), expected)
        self.assertTrue(stack.is_empty())


if __name__ == "__main__":
    unittest.main()