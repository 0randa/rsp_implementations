"""Tests for dijkstra.py. Run with: uv run pytest"""

import math

import dijkstra
import graph


def test_shorter_route_found_later():
    #     5
    #  A ---> C ---> D
    #  |      ^   1
    # 2|      |1
    #  +--> B +
    # A=0, B=1, C=2, D=3
    g = graph.Graph(4, directed=True)
    graph.insert_edge(g, 0, 2, 5)
    graph.insert_edge(g, 0, 1, 2)
    graph.insert_edge(g, 1, 2, 1)
    graph.insert_edge(g, 2, 3, 1)

    distance, parent = dijkstra.dijkstra(g, 0)

    assert distance == [0, 2, 3, 4]
    assert parent == [None, 0, 1, 2]


def test_unreachable_vertex():
    # A --4--> B
    # A --20--> C <--2-- D
    # A=0, B=1, C=2, D=3; nothing points to D
    g = graph.Graph(4, directed=True)
    graph.insert_edge(g, 0, 1, 4)
    graph.insert_edge(g, 0, 2, 20)
    graph.insert_edge(g, 3, 2, 2)

    distance, parent = dijkstra.dijkstra(g, 0)

    assert distance == [0, 4, 20, math.inf]
    assert parent == [None, 0, 0, None]


def test_negative_edge_gives_wrong_distance():
    # A --2--> B --2--> D
    # A --3--> C --3--> E
    # D --(-5)--> C
    # A=0, B=1, C=2, D=3, E=4
    g = graph.Graph(5, directed=True)
    graph.insert_edge(g, 0, 1, 2)
    graph.insert_edge(g, 0, 2, 3)
    graph.insert_edge(g, 1, 3, 2)
    graph.insert_edge(g, 3, 2, -5)
    graph.insert_edge(g, 2, 4, 3)

    distance, _ = dijkstra.dijkstra(g, 0)

    # wrong on purpose: the true distance to E is 2 (A, B, D, C, E).
    # C is locked at 3 before D is reached, so E is stuck at 3 + 3.
    assert distance[4] == 6
