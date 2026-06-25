"""Additional tests for datastructures.stack - covering remaining methods."""

import pytest

from src.datastructures.stack import Stack


class TestStackPeek:
    def test_peek(self):
        s = Stack()
        s.push(1)
        s.push(2)
        assert s.peek() == 2
        assert s.size() == 2  # peek shouldn't remove

    def test_peek_empty_raises(self):
        s = Stack()
        with pytest.raises(IndexError):
            s.peek()


class TestStackPopEmpty:
    def test_pop_empty_raises(self):
        s = Stack()
        with pytest.raises(IndexError):
            s.pop()


class TestStackUtilities:
    def test_size(self):
        s = Stack()
        assert s.size() == 0
        s.push(1)
        s.push(2)
        assert s.size() == 2

    def test_clear(self):
        s = Stack()
        s.push(1)
        s.push(2)
        s.clear()
        assert s.is_empty()
        assert s.size() == 0

    def test_contains(self):
        s = Stack()
        s.push(1)
        s.push(2)
        assert 1 in s
        assert 3 not in s

    def test_repr(self):
        s = Stack()
        s.push(1)
        s.push(2)
        assert repr(s) == "Stack([1, 2])"
