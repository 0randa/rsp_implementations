"""Tests for prims.py. Run with: uv run pytest"""

import pytest

import graph
import prims


@pytest.fixture
def g():
    #     1
    #  0 --- 1
    #  |   / |
    # 4|  2  |5
    #  | /   |
    #  2 --- 3
    #     3
    g = graph.Graph(4)
    graph.insert_edge(g, 0, 1, 1)
    graph.insert_edge(g, 0, 2, 4)
    graph.insert_edge(g, 1, 2, 2)
    graph.insert_edge(g, 1, 3, 5)
    graph.insert_edge(g, 2, 3, 3)
    return g


def test_prims_total_weight(g):
    # MST is 0-1 (1), 1-2 (2), 2-3 (3)
    _, total_weight = prims.prims(g, 0)
    assert total_weight == 6


def test_prims_edge_count(g):
    # a spanning tree on 4 nodes has 3 edges
    result, _ = prims.prims(g, 0)
    assert sum(len(children) for children in result.values()) == 3
