"""dijkstra's shortest paths."""

import heapq
import math

from graph import Graph

type Distances = list[float]
type Parents = list[int | None]


def dijkstra(g: Graph, start: int) -> tuple[Distances, Parents]:
    """Return shortest distances and parents from start. No negative weights.

    Time complexity: O(ElogV)
    """
    # visited
    visited = [False] * g.num_vertices

    # parent
    parent = [None] * g.num_vertices

    distance = [math.inf] * g.num_vertices

    distance[start] = 0
    pq = [(0, start)]

    # we use a priority queue

    # then we add all of the unvisited neighbours, and relax the weights

    while pq: # this will run max for all edges
        weight, node = heapq.heappop(pq)

        
        if visited[node]: # all visited neighbours will just 
            continue


        visited[node] = True
        # so we pop a node, then we mark the node as visited
        curr_neighbour = g.edges[node]

        while curr_neighbour is not None: # this takes O(E)

            # relaxation
            if visited[curr_neighbour.value]: # skip if it's already visited
                curr_neighbour = curr_neighbour.next
                continue

            if curr_neighbour.weight + weight < distance[curr_neighbour.value]:
                # set the distance
                distance[curr_neighbour.value] = curr_neighbour.weight + weight

                parent[curr_neighbour.value] = node
                # chuck it to the priority queue
                # at most V pushes
                heapq.heappush(pq, (curr_neighbour.weight + weight, curr_neighbour.value))
            
            curr_neighbour = curr_neighbour.next



    return (distance, parent)
