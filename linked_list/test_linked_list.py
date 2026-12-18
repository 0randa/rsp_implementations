"""Tests for linked_list.py. Run with: uv run pytest"""

import linked_list
import pytest

@pytest.fixture
def head():
    node1 = linked_list.create_node(7)
    node2 = linked_list.create_node(8)
    node3 = linked_list.create_node(6)
    node4 = linked_list.create_node(19)
    node1.next = node2
    node2.next = node3
    node3.next = node4
    return node1


def assert_values(head, expected_values):
    current = head
    for expected in expected_values:
        assert current is not None
        assert current.val == expected
        current = current.next
    assert current is None


def test_insert_at_head(head):
    new_head = linked_list.insert(head,0,5)

    # then it should look like 5 -> 7 -> 8 -> 6 -> 19
    assert new_head.val == 5
    assert new_head.next is head


def test_insert_in_middle(head):

    new_head = linked_list.insert(head, 2, 42)
    # 7 -> 8 -> 42 -> 6 -> 19

    assert_values(new_head, [7, 8, 42, 6, 19])



def test_insert_at_end(head):
    new_head = linked_list.insert(head, 4, 42)

    assert new_head is head

    assert_values(new_head, [7, 8, 6, 19, 42])


@pytest.mark.parametrize("index", [5, 1000])
def test_insert_out_of_range(head, index):
    with pytest.raises(IndexError):
        linked_list.insert(head, index, 42)

    assert_values(head, [7, 8, 6, 19])


def test_insert_negative_index(head):
    with pytest.raises(ValueError):
        linked_list.insert(head, -1, 42)

    assert_values(head, [7, 8, 6, 19])

def test_insert_head_none():

    new_head = linked_list.insert(None, 0, 42)
    assert_values(new_head, [42])



# deletion tests:

# if value is not found then we just return the head
# should I raise an error?

# if we delete the head, we just return head.next

# 7 -> 8 -> 42 -> 6 -> 19
# let's say want to delete 42
# 
# curr = 7, prev = None
# curr = 8, prev = 7
# curr = 42, prev = 8
# free(42), prev.next = curr.next 
 


# deleting from the tail is pretty self explanatory
def test_delete_value_at_head(head):
    new_head = linked_list.delete_value(head, 7)

    assert_values(new_head, [8, 6, 19])


def test_delete_value_at_tail(head):
    new_head = linked_list.delete_value(head, 19)

    assert_values(new_head, [7, 8, 6])


def test_delete_value_in_middle(head):
    new_head = linked_list.delete_value(head, 8)

    assert_values(new_head, [7, 6, 19])

def test_delete_value_from_empty_list():
    new_head = linked_list.delete_value(None, 42)

    assert new_head is None


def test_delete_value_first_match_in_middle(head):
    head.next.next.next.val = 8

    new_head = linked_list.delete_value(head, 8)

    assert new_head is head
    assert_values(new_head, [7, 6, 8])


def test_delete_value_first_match_at_head(head):
    head.next.next.next.val = 7

    new_head = linked_list.delete_value(head, 7)

    assert_values(new_head, [8, 6, 7])


def test_delete_value_missing_value(head):
    new_head = linked_list.delete_value(head, 42)

    assert new_head is head
    assert_values(new_head, [7, 8, 6, 19])


def test_delete_value_only_matching_node():
    head = linked_list.create_node(7)

    new_head = linked_list.delete_value(head, 7)

    assert new_head is None


def test_delete_value_missing_value_single_node():
    head = linked_list.create_node(7)

    new_head = linked_list.delete_value(head, 42)

    assert new_head is head
    assert_values(new_head, [7])

def test_delete_at_head(head):
    new_head = linked_list.delete_at(head, 0)

    assert_values(new_head, [8, 6, 19])


def test_delete_at_tail(head):
    new_head = linked_list.delete_at(head, 3)

    assert new_head is head
    assert_values(new_head, [7, 8, 6])


def test_delete_at_middle(head):
    new_head = linked_list.delete_at(head, 2)

    assert new_head is head
    assert_values(new_head, [7, 8, 19])


def test_delete_at_from_empty_list():
    new_head = linked_list.delete_at(None, 0)

    assert new_head is None


def test_delete_at_only_node():
    head = linked_list.create_node(7)

    new_head = linked_list.delete_at(head, 0)

    assert new_head is None


def test_delete_at_negative_index(head):
    with pytest.raises(ValueError):
        linked_list.delete_at(head, -1)

    assert_values(head, [7, 8, 6, 19])


def test_delete_at_negative_index_from_empty_list():
    with pytest.raises(ValueError):
        linked_list.delete_at(None, -1)


def test_delete_at_with_duplicate_values():
    head = linked_list.List(7, linked_list.List(8, linked_list.List(7)))

    new_head = linked_list.delete_at(head, 2)

    assert new_head is head
    assert_values(new_head, [7, 8])

@pytest.mark.parametrize("index", [4, 1000])
def test_delete_at_out_of_range(head, index):
    with pytest.raises(IndexError):
        linked_list.delete_at(head, index)

    assert_values(head, [7, 8, 6, 19])


def test_delete_at_out_of_range_single_node():
    head = linked_list.create_node(7)

    with pytest.raises(IndexError):
        linked_list.delete_at(head, 1)

    assert_values(head, [7])


def test_delete_at_large_index_from_empty_list():
    new_head = linked_list.delete_at(None, 1000)

    assert new_head is None

@pytest.mark.parametrize("index", [1, 1000])
def test_insert_out_of_range_empty_list(index):
    with pytest.raises(IndexError):
        linked_list.insert(None, index, 42)


def test_insert_at_end_single_node():
    head = linked_list.create_node(7)

    new_head = linked_list.insert(head, 1, 42)

    assert new_head is head
    assert_values(new_head, [7, 42])

@pytest.mark.parametrize("value", [42, 0, -5, 7])
def test_append_to_prefilled_list(head, value):
    new_head = linked_list.append(head, value)

    assert new_head is head
    assert_values(new_head, [7, 8, 6, 19, value])


def test_append_to_empty_list():
    new_head = linked_list.append(None, 42)

    assert_values(new_head, [42])


def test_append_to_single_node():
    head = linked_list.create_node(7)

    new_head = linked_list.append(head, 42)

    assert new_head is head
    assert_values(new_head, [7, 42])


@pytest.mark.parametrize("value", [42, 0, -5, 7])
def test_prepend_to_prefilled_list(head, value):
    new_head = linked_list.prepend(head, value)

    assert new_head.next is head
    assert_values(new_head, [value, 7, 8, 6, 19])


def test_prepend_to_empty_list():
    new_head = linked_list.prepend(None, 42)

    assert_values(new_head, [42])


def test_prepend_to_single_node():
    head = linked_list.create_node(7)

    new_head = linked_list.prepend(head, 42)

    assert new_head.next is head
    assert_values(new_head, [42, 7])

def test_search_at_head(head):
    found = linked_list.search(head, 7)

    assert found is head
    assert_values(head, [7, 8, 6, 19])


def test_search_at_tail(head):
    found = linked_list.search(head, 19)

    assert found is head.next.next.next
    assert_values(head, [7, 8, 6, 19])


def test_search_in_middle(head):
    found = linked_list.search(head, 8)

    assert found is head.next
    assert_values(head, [7, 8, 6, 19])


def test_search_missing_value(head):
    found = linked_list.search(head, 42)

    assert found is None
    assert_values(head, [7, 8, 6, 19])


def test_search_empty_list():
    found = linked_list.search(None, 42)

    assert found is None


def test_search_single_node():
    head = linked_list.create_node(7)

    found = linked_list.search(head, 7)

    assert found is head
    assert_values(head, [7])


def test_search_missing_value_single_node():
    head = linked_list.create_node(7)

    found = linked_list.search(head, 42)

    assert found is None
    assert_values(head, [7])


def test_search_returns_first_match():
    head = linked_list.List(7, linked_list.List(8, linked_list.List(8)))

    found = linked_list.search(head, 8)

    assert found is head.next
    assert_values(head, [7, 8, 8])


@pytest.mark.parametrize("value", [0, -5])
def test_search_zero_and_negative_values(value):
    head = linked_list.List(7, linked_list.List(value))

    found = linked_list.search(head, value)

    assert found is head.next
    assert_values(head, [7, value])

