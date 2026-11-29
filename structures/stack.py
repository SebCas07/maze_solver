class EmptyStackError(Exception):
    """Raised when an item is requested from an empty stack."""


class _Node:
    __slots__ = ("item", "below")

    def __init__(self, item, below=None):
        self.item = item
        self.below = below


class LinkedStack:
    """A LIFO stack backed by a singly linked chain."""

    def __init__(self):
        self._top = None
        self._size = 0

    def push(self, item):
        self._top = _Node(item, self._top)
        self._size += 1

    def pop(self):
        if self.is_empty():
            raise EmptyStackError("cannot pop from an empty stack")

        old_top = self._top
        self._top = old_top.below
        self._size -= 1
        return old_top.item

    def peek(self):
        if self.is_empty():
            raise EmptyStackError("cannot peek at an empty stack")

        return self._top.item

    def is_empty(self):
        return self._top is None

    def size(self):
        return self._size

    def to_list(self):
        result = [None] * self._size
        index = self._size - 1
        node = self._top

        while node is not None:
            result[index] = node.item
            index -= 1
            node = node.below

        return result

    def __len__(self):
        return self._size

    def __repr__(self):
        return f"LinkedStack({self.to_list()})"

