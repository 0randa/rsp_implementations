"""Tests for edit_distance.py. Run with: uv run pytest dp"""

from edit_distance import edit_distance
import pytest
# TODO: write tests for
# - both strings empty
def test_both_strings_empty():
    # both strings empty -- return 0
    assert edit_distance("", "") == 0

# - one string empty (each way round)
def test_one_string_empty_but_other_isnt():
    #  - return the length of the non empty string
    assert edit_distance("hi", "") == 2
    assert edit_distance("", "hi") == 2


# - identical strings - return 0
def test_identical_strings():
    assert edit_distance("hi", "hi") == 0

# - "cat" -> "act" -> it's 2
def test_cat_to_act():
    assert edit_distance("cat", "act") == 2

# - "abc" -> "abd" -> is 1
def test_abc_to_abd():
    assert edit_distance("abc", "abd") == 1

# - "kitten" -> "sitting": substitute k->s, substitute e->i, insert g
def test_kitten_to_sitting():
    assert edit_distance("kitten", "sitting") == 3
