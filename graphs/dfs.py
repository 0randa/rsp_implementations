"""dfs."""

from graph import Graph


def dfs(g: Graph, start: int) -> list[int]:
    """Return the vertices reachable from start, in depth-first order (recursive).

    Time complexity: O(V + E).
    """

    visited = set()
    result = []
    def dfs_helper(g, node, visited):
        if node in visited:
            return

        curr = g.edges[node]
        result.append(node)
        visited.add(node)

        while curr is not None:
            dfs_helper(g, curr.value, visited)
            curr = curr.next


    dfs_helper(g, start, visited=visited)

    return result
