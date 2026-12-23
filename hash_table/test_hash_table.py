import pytest
from hash_table import HashTable

K1, K2, K3 = 2, 10, 18  # hash to 2 (key % 8)
K5, K6 = 5, 13  # hash to 5
K7, K8 = 6, 14  # hash to 6


def layout(table):
    return [None if slot is None else (slot.key, slot.value) for slot in table.slots]


def make_a1():
    table = HashTable(8)
    for key, value in [(K1, "v1"), (K2, "v2"), (K5, "v5"), (K7, "v7")]:
        table.insert(key, value)
    return table


def test_search_finds_shifted_key_after_delete():
    table = make_a1()
    table.delete(K1)
    assert table.search(K2) == "v2"
    assert table.num_slots == 5


def test_search_missing_key_raises():
    table = make_a1()
    with pytest.raises(ValueError):
        table.search(99)


def test_delete_missing_key_is_noop():
    table = make_a1()
    before = layout(table)
    table.delete(99)
    assert layout(table) == before
    assert table.num_slots == 4


def test_delete_merges_clusters_and_keeps_tail_reachable():
    table = HashTable(8)
    for key, value in [(K5, "v5"), (K7, "v7"), (K8, "v8")]:
        table.insert(key, value)
    table.delete(K5)
    assert table.search(K7) == "v7"
    assert table.search(K8) == "v8"
    assert table.num_slots == 6


def test_wrap_around_insert_and_search():
    table = HashTable(4)
    for key, val in [(3, "a"), (7, "b"), (11, "c")]:
        table.insert(key, val)
    assert layout(table) == [(11, "c"), None, (3, "a"), (7, "b")]
    assert table.search(11) == "c"


def test_full_table_insert_raises_and_delete_frees_slot():
    table = HashTable(2)
    table.insert(1, "a")
    table.insert(2, "b")
    assert table.num_slots == 0
    with pytest.raises(ValueError):
        table.insert(3, "c")
    table.delete(1)
    assert table.num_slots == 1
    table.insert(3, "c")
    assert table.search(3) == "c"


@pytest.mark.parametrize("bad_size", [0, -1])
def test_invalid_capacity_raises(bad_size):
    with pytest.raises(ValueError):
        HashTable(bad_size)