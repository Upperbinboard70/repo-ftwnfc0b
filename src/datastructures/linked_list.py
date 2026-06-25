"""Linked list data structure implementation."""


class Node:
    """A node in the linked list."""

    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    """A singly linked list implementation."""

    def __init__(self):
        self.head = None
        self._size = 0

    def append(self, data):
        """Add a node to the end of the list."""
        new_node = Node(data)
        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
        self._size += 1

    def prepend(self, data):
        """Add a node to the beginning of the list."""
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
        self._size += 1

    def delete(self, data):
        """Delete the first node with the given data. Raises ValueError if not found."""
        if not self.head:
            raise ValueError(f"Value {data} not found in list")
        if self.head.data == data:
            self.head = self.head.next
            self._size -= 1
            return
        current = self.head
        while current.next:
            if current.next.data == data:
                current.next = current.next.next
                self._size -= 1
                return
            current = current.next
        raise ValueError(f"Value {data} not found in list")

    def find(self, data):
        """Find the first node with the given data. Returns the node or None."""
        current = self.head
        while current:
            if current.data == data:
                return current
            current = current.next
        return None

    def insert_at(self, index, data):
        """Insert data at a specific index. Raises IndexError if out of range."""
        if index < 0 or index > self._size:
            raise IndexError(f"Index {index} out of range")
        if index == 0:
            self.prepend(data)
            return
        new_node = Node(data)
        current = self.head
        for _ in range(index - 1):
            current = current.next
        new_node.next = current.next
        current.next = new_node
        self._size += 1

    def reverse(self):
        """Reverse the linked list in place."""
        prev = None
        current = self.head
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev

    def to_list(self):
        """Convert the linked list to a Python list."""
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result

    def is_empty(self):
        """Check if the list is empty."""
        return self.head is None

    def size(self):
        """Return the number of elements in the list."""
        return self._size

    def __contains__(self, data):
        """Check if data is in the list."""
        return self.find(data) is not None

    def __repr__(self):
        return f"LinkedList({self.to_list()})"
