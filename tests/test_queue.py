"""Comprehensive tests for datastructures.queue module."""

import pytest

from src.datastructures.queue import Queue


class TestQueueEnqueueDequeue:
    def test_enqueue_and_dequeue(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        assert q.dequeue() == 1
        assert q.dequeue() == 2

    def test_fifo_order(self):
        q = Queue()
        q.enqueue("a")
        q.enqueue("b")
        q.enqueue("c")
        assert q.dequeue() == "a"
        assert q.dequeue() == "b"
        assert q.dequeue() == "c"

    def test_dequeue_empty_raises(self):
        q = Queue()
        with pytest.raises(IndexError):
            q.dequeue()


class TestQueueFrontRear:
    def test_front(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        assert q.front() == 1

    def test_rear(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        assert q.rear() == 2

    def test_front_empty_raises(self):
        q = Queue()
        with pytest.raises(IndexError):
            q.front()

    def test_rear_empty_raises(self):
        q = Queue()
        with pytest.raises(IndexError):
            q.rear()


class TestQueueUtilities:
    def test_is_empty(self):
        q = Queue()
        assert q.is_empty() is True
        q.enqueue(1)
        assert q.is_empty() is False

    def test_size(self):
        q = Queue()
        assert q.size() == 0
        q.enqueue(1)
        q.enqueue(2)
        assert q.size() == 2

    def test_clear(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        q.clear()
        assert q.is_empty()
        assert q.size() == 0

    def test_contains(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        assert 1 in q
        assert 3 not in q

    def test_repr(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        assert repr(q) == "Queue([1, 2])"
