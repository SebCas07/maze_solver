import unittest

from structures.linked_queue import EmptyQueueError, LinkedQueue


class LinkedQueueTests(unittest.TestCase):
    def test_dequeue_last_item_then_enqueue_again(self):
        queue = LinkedQueue()
        queue.enqueue("old")

        self.assertEqual(queue.dequeue(), "old")
        queue.enqueue("new")

        self.assertEqual(queue.peek(), "new")
        self.assertEqual(queue.dequeue(), "new")
        self.assertTrue(queue.is_empty())

    def test_new_queue_is_empty(self):
        queue = LinkedQueue()

        self.assertTrue(queue.is_empty())
        self.assertEqual(queue.size(), 0)

    def test_enqueue_and_dequeue_follow_fifo_order(self):
        queue = LinkedQueue()
        for item in (1, 2, 3):
            queue.enqueue(item)

        self.assertEqual([queue.dequeue(), queue.dequeue(), queue.dequeue()], [1, 2, 3])

    def test_peek_returns_front_without_changing_size(self):
        queue = LinkedQueue()
        queue.enqueue("front")
        queue.enqueue("back")

        self.assertEqual(queue.peek(), "front")
        self.assertEqual(queue.size(), 2)
        self.assertEqual(queue.to_list(), ["front", "back"])

    def test_size_and_is_empty_through_mixed_operations(self):
        queue = LinkedQueue()
        queue.enqueue(1)
        queue.enqueue(2)

        self.assertEqual(queue.size(), 2)
        self.assertFalse(queue.is_empty())
        self.assertEqual(queue.dequeue(), 1)

        queue.enqueue(3)
        self.assertEqual(queue.size(), 2)
        self.assertFalse(queue.is_empty())
        self.assertEqual(queue.dequeue(), 2)
        self.assertEqual(queue.dequeue(), 3)
        self.assertEqual(queue.size(), 0)
        self.assertTrue(queue.is_empty())

    def test_to_list_is_front_to_back_without_mutation(self):
        queue = LinkedQueue()
        queue.enqueue(1)
        queue.enqueue(2)
        queue.enqueue(3)

        self.assertEqual(queue.to_list(), [1, 2, 3])
        self.assertEqual(queue.size(), 3)
        self.assertEqual(queue.peek(), 1)

    def test_dequeue_and_peek_raise_on_empty_queue(self):
        queue = LinkedQueue()

        with self.assertRaises(EmptyQueueError):
            queue.dequeue()
        with self.assertRaises(EmptyQueueError):
            queue.peek()

    def test_queue_can_hold_none(self):
        queue = LinkedQueue()
        queue.enqueue(None)

        self.assertFalse(queue.is_empty())
        self.assertIsNone(queue.peek())
        self.assertIsNone(queue.dequeue())
        self.assertTrue(queue.is_empty())

    def test_large_queue(self):
        queue = LinkedQueue()
        for item in range(100_000):
            queue.enqueue(item)

        self.assertEqual(queue.size(), 100_000)
        for expected in range(100_000):
            self.assertEqual(queue.dequeue(), expected)
        self.assertTrue(queue.is_empty())


if __name__ == "__main__":
    unittest.main()