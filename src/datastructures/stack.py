"""Stack data structure implementation."""


class Stack:
    """A last-in, first-out (LIFO) data structure."""

    def __init__(self):
        self._items = []

    def push(self, item):
        """Push an item onto the stack."""
        self._items.append(item)

    def pop(self):
        """Remove and return the top item. Raises IndexError if empty."""
        if self.is_empty():
            raise IndexError("Cannot pop from an empty stack")
        return self._items.pop()

    def peek(self):
        """Return the top item without removing it. Raises IndexError if empty."""
        if self.is_empty():
            raise IndexError("Cannot peek at an empty stack")
        return self._items[-1]

    def is_empty(self):
        """Check if the stack is empty."""
        return len(self._items) == 0

    def size(self):
        """Return the number of items in the stack."""
        return len(self._items)

    def clear(self):
        """Remove all items from the stack."""
        self._items = []

    def __contains__(self, item):
        """Check if an item is in the stack."""
        return item in self._items

    def __repr__(self):
        return f"Stack({self._items})"
