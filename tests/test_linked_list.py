"""Comprehensive tests for datastructures.linked_list module."""

import pytest

from src.datastructures.linked_list import LinkedList, Node


class TestNode:
    def test_node_creation(self):
        node = Node(42)
        assert node.data == 42
        assert node.next is None


class TestLinkedListAppend:
    def test_append_to_empty(self):
        ll = LinkedList()
        ll.append(1)
        assert ll.to_list() == [1]
        assert ll.size() == 1

    def test_append_multiple(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.to_list() == [1, 2, 3]
        assert ll.size() == 3


class TestLinkedListPrepend:
    def test_prepend_to_empty(self):
        ll = LinkedList()
        ll.prepend(1)
        assert ll.to_list() == [1]
        assert ll.size() == 1

    def test_prepend_multiple(self):
        ll = LinkedList()
        ll.prepend(3)
        ll.prepend(2)
        ll.prepend(1)
        assert ll.to_list() == [1, 2, 3]


class TestLinkedListDelete:
    def test_delete_head(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        ll.delete(1)
        assert ll.to_list() == [2, 3]
        assert ll.size() == 2

    def test_delete_middle(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        ll.delete(2)
        assert ll.to_list() == [1, 3]

    def test_delete_tail(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        ll.delete(3)
        assert ll.to_list() == [1, 2]

    def test_delete_only_element(self):
        ll = LinkedList()
        ll.append(1)
        ll.delete(1)
        assert ll.to_list() == []
        assert ll.is_empty()

    def test_delete_not_found(self):
        ll = LinkedList()
        ll.append(1)
        with pytest.raises(ValueError):
            ll.delete(99)

    def test_delete_from_empty(self):
        ll = LinkedList()
        with pytest.raises(ValueError):
            ll.delete(1)


class TestLinkedListFind:
    def test_find_existing(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        node = ll.find(2)
        assert node is not None
        assert node.data == 2

    def test_find_head(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        node = ll.find(1)
        assert node.data == 1

    def test_find_not_existing(self):
        ll = LinkedList()
        ll.append(1)
        assert ll.find(99) is None

    def test_find_in_empty(self):
        ll = LinkedList()
        assert ll.find(1) is None


class TestLinkedListInsertAt:
    def test_insert_at_beginning(self):
        ll = LinkedList()
        ll.append(2)
        ll.append(3)
        ll.insert_at(0, 1)
        assert ll.to_list() == [1, 2, 3]

    def test_insert_at_middle(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(3)
        ll.insert_at(1, 2)
        assert ll.to_list() == [1, 2, 3]

    def test_insert_at_end(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.insert_at(2, 3)
        assert ll.to_list() == [1, 2, 3]

    def test_insert_at_negative_index(self):
        ll = LinkedList()
        ll.append(1)
        with pytest.raises(IndexError):
            ll.insert_at(-1, 0)

    def test_insert_at_out_of_range(self):
        ll = LinkedList()
        ll.append(1)
        with pytest.raises(IndexError):
            ll.insert_at(5, 0)


class TestLinkedListReverse:
    def test_reverse_multiple(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        ll.reverse()
        assert ll.to_list() == [3, 2, 1]

    def test_reverse_single(self):
        ll = LinkedList()
        ll.append(1)
        ll.reverse()
        assert ll.to_list() == [1]

    def test_reverse_empty(self):
        ll = LinkedList()
        ll.reverse()
        assert ll.to_list() == []


class TestLinkedListOther:
    def test_is_empty_true(self):
        ll = LinkedList()
        assert ll.is_empty() is True

    def test_is_empty_false(self):
        ll = LinkedList()
        ll.append(1)
        assert ll.is_empty() is False

    def test_contains_true(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        assert 2 in ll

    def test_contains_false(self):
        ll = LinkedList()
        ll.append(1)
        assert 99 not in ll

    def test_repr(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        assert repr(ll) == "LinkedList([1, 2])"
