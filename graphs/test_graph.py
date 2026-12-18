"""Tests for graph.py. Run with: uv run pytest"""

import graph


def neighbours(g, v):
    out = []
    curr = g.edges[v]
    while curr is not None:
        out.append(curr.value)
        curr = curr.next
    return out


def test_new_graph():
    g = graph.Graph(3)
    assert g.num_vertices == 3
    assert g.num_edges == 0
    assert g.edges == [None, None, None]


def test_insert_edge_both_directions():
    g = graph.Graph(3)
    graph.insert_edge(g, 0, 1)

    assert neighbours(g, 0) == [1]
    assert neighbours(g, 1) == [0]
    assert neighbours(g, 2) == []
    assert g.num_edges == 1


def test_insert_multiple_edges():
    g = graph.Graph(4)
    graph.insert_edge(g, 0, 1)
    graph.insert_edge(g, 0, 2)

    assert neighbours(g, 0) == [1, 2]
    assert g.num_edges == 2


def test_insert_duplicate_edge():
    g = graph.Graph(3)
    graph.insert_edge(g, 0, 1)
    graph.insert_edge(g, 0, 1)
    graph.insert_edge(g, 1, 0)

    assert neighbours(g, 0) == [1]
    assert neighbours(g, 1) == [0]
    assert g.num_edges == 1


def test_is_adjacent():
    g = graph.Graph(3)
    graph.insert_edge(g, 0, 1)

    assert graph.is_adjacent(g, 0, 1) is True
    assert graph.is_adjacent(g, 1, 0) is True
    assert graph.is_adjacent(g, 0, 2) is False
