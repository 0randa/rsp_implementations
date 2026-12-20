"""graph."""

# TODO: design and implement.

class AdjNode:
    # value
    # next pointer
    def __init__(self, value = 0, weight=1):
        self.value = value
        self.next = None
        self.weight = weight # undirected graphs will have a default weight of 1

class Graph:

    # you would have vertices, and they point to the first element of it's edges?

    # [neighs, None, None, neigh, None ]
    # we have an array of edges, and each element in the index is a pointer to it's neighbours
    def __init__(self, num_vertices, directed = False):
        self.edges = [None] * num_vertices
        self.num_edges = 0
        self.num_vertices = num_vertices
        self.directed = directed

    def is_directed(self) -> bool:
        """
        getter function to return if the graph is directed.
        """
        return self.directed

    def get_num_vertices(self) -> int:
        """returns the number of vertices"""
        return self.num_vertices

def insert_helper(adj_list, dest, weight=1):
    """
    our insert is O(n), although there can be faster methods, like inserting at the head to make it O(1)
    i find that it's more intuitive that edges are inserted in order.
    """
    if not adj_list:
        adj_list = AdjNode(dest, weight)
    else:
        curr = adj_list
        while curr.next != None:
            curr = curr.next
        curr.next = AdjNode(dest, weight) 

    return adj_list

def is_adjacent(g, u, v):

    def helper(g, u, v):
        if not g.edges[u]:
            return False

        curr = g.edges[u]

        while curr is not None:
            if curr.value == v:
                return True
            curr = curr.next

        return False
    if g.is_directed():
        return helper(g, u,v)
    
    return helper(g, u,v) and helper(g, v, u)
    

        

def insert_edge(g, u, v, weight=1):
    # check if the edge already exists
    if not is_adjacent(g, u, v):
        g.edges[u] = insert_helper(g.edges[u], v, weight)

        # if its undirected, add the edge to both sides
        if not g.is_directed():
            g.edges[v] = insert_helper(g.edges[v], u, weight)
        g.num_edges += 1
    
# num_vertices
# num_edges
def delete_edge(g, u, v):
    pass