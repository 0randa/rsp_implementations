"""Tests for binary_tree.py. Run with: uv run pytest"""

import binary_tree
import pytest

# TODO: write tests as plain functions named test_*, using assert.
@pytest.fixture
def root():
    #         4
    #       /   \
    #      2     6
    #     / \   / \
    #    1   3 5   7
    node1, node2, node3, node4, node5, node6, node7 = (
        binary_tree.Tree(v) for v in range(1, 8)
    )

    # 4.left, 4.right = 2,6
    # 2.left, 2.right = 1,3
    # 6.left, 6.right = 5,7
    node4.left, node4.right = node2, node6
    node2.left, node2.right = node1, node3
    node6.left, node6.right = node5, node7
    return node4

def test_insert_empty():
    new_root = binary_tree.insert(None, 1)

    assert new_root is not None
    assert new_root.val == 1
    assert new_root.left is None
    assert new_root.right is None

def test_insert_test1(root):
    # insert 0, then node1.left = 0. everything else remains unchanged
    assert binary_tree.insert(root, 0) is root

    node1 = root.left.left
    assert node1.left.val == 0
    assert node1.left.left is None
    assert node1.left.right is None
    assert node1.right is None
    assert root.right.right.right is None

def test_insert_test2(root):
    # insert 8, then node7.right = 8. everything else remains unchanged.
    assert binary_tree.insert(root, 8) is root

    node7 = root.right.right
    assert node7.right.val == 8
    assert node7.right.left is None
    assert node7.right.right is None
    assert node7.left is None
    assert root.left.left.left is None

def test_duplicate(root):
    # insert 4, an error would be raised
    with pytest.raises(ValueError):
        binary_tree.insert(root, 4)

def test_insert_recursive_empty():
    new_root = binary_tree.insert_recursive(None, 1)

    assert new_root is not None
    assert new_root.val == 1
    assert new_root.left is None
    assert new_root.right is None

def test_insert_recursive_test1(root):
    # insert 0, then node1.left = 0. everything else remains unchanged
    assert binary_tree.insert_recursive(root, 0) is root

    node1 = root.left.left
    assert node1.left.val == 0
    assert node1.left.left is None
    assert node1.left.right is None
    assert node1.right is None
    assert root.right.right.right is None

def test_insert_recursive_test2(root):
    # insert 8, then node7.right = 8. everything else remains unchanged.
    assert binary_tree.insert_recursive(root, 8) is root

    node7 = root.right.right
    assert node7.right.val == 8
    assert node7.right.left is None
    assert node7.right.right is None
    assert node7.left is None
    assert root.left.left.left is None

def test_insert_recursive_duplicate(root):
    # insert 4, an error would be raised
    with pytest.raises(ValueError):
        binary_tree.insert_recursive(root, 4)

def test_search_empty():
    assert binary_tree.search(None, 1) is False

def test_search_found(root):
    # root, an inner node, a leaf on each side
    for value in [4, 2, 1, 7]:
        assert binary_tree.search(root, value) is True

def test_search_not_found(root):
    # below the smallest, above the largest, and between nodes
    for value in [0, 8, 100]:
        assert binary_tree.search(root, value) is False


def test_delete_root(root):
    # delete 4 (two children, successor 5 is deep in the right subtree)
    #         5
    #       /   \
    #      2     6
    #     / \     \
    #    1   3     7
    new_root = binary_tree.delete(root, 4)

    assert new_root.val == 5
    assert new_root.left.val == 2
    assert new_root.left.left.val == 1
    assert new_root.left.right.val == 3
    assert new_root.right.val == 6
    assert new_root.right.left is None
    assert new_root.right.right.val == 7

def test_delete_leaf(root):
    # delete 1
    #         4
    #       /   \
    #      2     6
    #       \   / \
    #        3 5   7
    assert binary_tree.delete(root, 1) is root

    assert root.left.val == 2
    assert root.left.left is None
    assert root.left.right.val == 3
    assert root.right.val == 6

def test_delete_node(root):
    # delete 2 (two children, so 3, its successor, takes its place)
    #         4
    #       /   \
    #      3     6
    #     /     / \
    #    1     5   7
    assert binary_tree.delete(root, 2) is root

    assert root.left.val == 3
    assert root.left.left.val == 1
    assert root.left.right is None
    assert root.right.val == 6

def test_delete_one_child():
    # start tree
    #         4
    #       /   \
    #      2     6
    #     /       \
    #    1        7


    # after one deletion (delete 2) tree
    #         4
    #       /   \
    #      1     6
    #            \
    #             7

    # after 2nd deletion (delete 6)
    #         4
    #       /   \
    #      1     7
    #
    Tree = binary_tree.Tree
    root = Tree(4, Tree(2, Tree(1)), Tree(6, None, Tree(7)))

    # delete 2 (only a left child): 1 moves up
    assert binary_tree.delete(root, 2) is root
    assert root.left.val == 1
    assert root.left.left is None
    assert root.left.right is None
    assert root.right.val == 6
    assert root.right.right.val == 7

    # delete 6 (only a right child): 7 moves up
    assert binary_tree.delete(root, 6) is root
    assert root.left.val == 1
    assert root.right.val == 7
    assert root.right.left is None
    assert root.right.right is None


def test_value_not_in_tree(root):
    # 100 not in the tree
    assert binary_tree.delete(root, 100) is root
    assert binary_tree.delete(root, 4.5) is root

    # tree unchanged: same shape and values as the fixture
    assert root.val == 4
    assert (root.left.val, root.right.val) == (2, 6)
    assert (root.left.left.val, root.left.right.val) == (1, 3)
    assert (root.right.left.val, root.right.right.val) == (5, 7)
    for leaf in (root.left.left, root.left.right, root.right.left, root.right.right):
        assert leaf.left is None and leaf.right is None

def test_delete_successor_with_right_child():
    # start tree           after delete 4
    #         4                  5
    #       /   \              /   \
    #      2     8            2     8
    #     / \   / \          / \   / \
    #    1   3 5   9        1   3 6   9
    #           \
    #            6
    Tree = binary_tree.Tree
    root = Tree(4, Tree(2, Tree(1), Tree(3)), Tree(8, Tree(5, None, Tree(6)), Tree(9)))

    new_root = binary_tree.delete(root, 4)

    assert new_root.val == 5
    assert new_root.left.val == 2
    assert (new_root.left.left.val, new_root.left.right.val) == (1, 3)
    assert new_root.right.val == 8
    assert new_root.right.left.val == 6
    assert new_root.right.right.val == 9
    assert new_root.right.left.left is None
    assert new_root.right.left.right is None
