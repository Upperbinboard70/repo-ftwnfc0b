"""Queue data structure implementation."""

from collections import deque


class Queue:
    """A first-in, first-out (FIFO) data structure."""

    def __init__(self):
        self._items = deque()

    def enqueue(self, item):
        """Add an item to the back of the queue."""
        self._items.append(item)

    def dequeue(self):
        """Remove and return the front item. Raises IndexError if empty."""
        if self.is_empty():
            raise IndexError("Cannot dequeue from an empty queue")
        return self._items.popleft()

    def front(self):
        """Return the front item without removing it. Raises IndexError if empty."""
        if self.is_empty():
            raise IndexError("Cannot peek at an empty queue")
        return self._items[0]

    def rear(self):
        """Return the rear item without removing it. Raises IndexError if empty."""
        if self.is_empty():
            raise IndexError("Cannot peek at an empty queue")
        return self._items[-1]

    def is_empty(self):
        """Check if the queue is empty."""
        return len(self._items) == 0

    def size(self):
        """Return the number of items in the queue."""
        return len(self._items)

    def clear(self):
        """Remove all items from the queue."""
        self._items.clear()

    def __contains__(self, item):
        """Check if an item is in the queue."""
        return item in self._items

    def __repr__(self):
        return f"Queue({list(self._items)})"
