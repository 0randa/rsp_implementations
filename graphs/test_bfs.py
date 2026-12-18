"""Tests for bfs.py. Run with: uv run pytest"""

import pytest

import bfs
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


def test_bfs_order(g):
    # level by level: 0, then 1 and 2, then 3
    assert bfs.bfs(g, 0) == [0, 1, 2, 3]


def test_bfs_skips_unreachable(g):
    # 4 has no edges, so starting there only visits itself
    assert bfs.bfs(g, 4) == [4]
