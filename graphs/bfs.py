"""bfs."""


from graph import Graph
from collections import deque

def bfs(g: Graph, start: int) -> list[int]:
    """Return the vertices reachable from start, in breadth-first order.

    Time complexity: O(V + E).
    """
    visited = {start}
    result = []
    q = deque([start])
    # initiaise a visit set, mark start as visited
    # then we also chuck start to the queue
    while q:

        # pop from the queue, then we add its neighbours
        for _ in range(len(q)):
            item = q.popleft()
            curr = g.edges[item] # 1- > 2
            while curr is not None:
                if curr.value not in visited:
                    visited.add(curr.value) # add 0
                    q.append(curr.value)
                
                curr = curr.next

            result.append(item) # add 0

    return result
        # if a neighbour is visited, we continue

