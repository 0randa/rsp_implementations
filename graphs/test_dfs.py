"""Tests for dfs.py. Run with: uv run pytest"""

import pytest

import dfs
import graph


@pytest.fixture
def g():
    #    0
    #   / \
    #  1   2     4  (not connected)
    #   \ /
    #    3
    g = graph.Graph(5)
    graph.insert_edge(g, 0, 1)
    graph.insert_edge(g, 0, 2)
    graph.insert_edge(g, 1, 3)
    graph.insert_edge(g, 2, 3)
    return g


def test_dfs_order(g):
    # goes deep first: 0 -> 1 -> 3 -> 2 (BFS would give 0, 1, 2, 3)
    assert dfs.dfs(g, 0) == [0, 1, 3, 2]


def test_dfs_skips_unreachable(g):
    # 4 has no edges, so starting there only visits itself
    assert dfs.dfs(g, 4) == [4]
