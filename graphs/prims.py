"""prim's minimum spanning tree."""

from collections import defaultdict, deque
import heapq
# Graph: adjacency list of weighted edges, {node: [(neighbour, weight), ...]}.
Graph = dict[str, list[tuple[str, int]]]


def prims(graph: Graph, start: int = 0) -> Graph:
    """Return the MST edges (u, v, weight) of the component containing start.

    Time complexity: O(E log V) with a heap.
    """
    if graph.is_directed():
        raise ValueError("prim only works on undirected graphs")

    # pick a node: chuck it to the visit set
    #     1
    #  A --- B
    #  |   / |
    # 4|  2  |5
    #  | /   |
    #  C --- D
    #     3
    visited = set()
    pq = [] # weight, from, to

    result = defaultdict(list)
    total_weight = 0
    def add_edges(node):


        visited.add(node)
        curr = graph.edges[node]

        while curr is not None:
            if curr.value not in visited:

                heapq.heappush(pq, (curr.weight, node, curr.value))
            curr = curr.next
    
    add_edges(start)

    while pq:
        weight, src, dest = heapq.heappop(pq)

        if dest in visited:
            continue
        add_edges(dest)

        result[src].append((dest, weight))

        total_weight += weight

    
    return (result, total_weight)
