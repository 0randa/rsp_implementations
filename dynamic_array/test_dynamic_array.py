"""Tests for dynamic_array.py. Run with: uv run pytest dynamic_array"""

import pytest
from dynamic_array import DynamicArray


def make(values, capacity=1):
    array = DynamicArray(capacity)
    for value in values:
        array.append(value)
    return array


def items(array):
    return [array.get(i) for i in range(len(array))]


def test_new_array_is_empty():
    assert len(DynamicArray()) == 0


def test_append_one_item():
    array = make([7])
    assert len(array) == 1
    assert array.get(0) == 7


@pytest.mark.parametrize("capacity", [1, 4])
@pytest.mark.parametrize("count", [2, 4, 5, 100])
def test_append_keeps_every_item_in_order(capacity, count):
    array = make(range(count), capacity)
    assert len(array) == count
    assert items(array) == list(range(count))


def test_set_changes_only_that_item():
    array = make([10, 20, 30])
    array.set(1, 99)
    assert items(array) == [10, 99, 30]


# Capacity 8 leaves unused space after the last item.
@pytest.mark.parametrize("index", [-1, 3, 4, 100])
def test_index_out_of_range(index):
    array = make([10, 20, 30], capacity=8)
    with pytest.raises(IndexError):
        array.get(index)
    with pytest.raises(IndexError):
        array.set(index, 99)
    assert items(array) == [10, 20, 30]


def test_get_from_empty_array():
    with pytest.raises(IndexError):
        DynamicArray().get(0)


def test_pop_returns_items_from_the_end():
    array = make([10, 20, 30])
    assert [array.pop(), array.pop()] == [30, 20]
    assert items(array) == [10]


def test_popped_index_is_out_of_range():
    array = make([10, 20])
    array.pop()
    with pytest.raises(IndexError):
        array.get(1)


def test_pop_from_empty_array():
    array = DynamicArray()
    with pytest.raises(IndexError):
        array.pop()
    assert len(array) == 0


def test_append_after_popping_everything():
    array = make([10, 20])
    array.pop()
    array.pop()
    array.append(30)
    assert items(array) == [30]


def test_pop_most_items_then_append():
    array = make(range(100))
    for expected in range(99, 2, -1):
        assert array.pop() == expected
    array.append(50)
    assert items(array) == [0, 1, 2, 50]
