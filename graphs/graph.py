"""graph."""

# TODO: design and implement.

class AdjNode:
    # value
    # next pointer
    def __init__(self, value = 0):
        self.value = value
        self.next = None

class Graph:

    # you would have vertices, and they point to the first element of it's edges?

    # [neighs, None, None, neigh, None ]
    # we have an array of edges, and each element in the index is a pointer to it's neighbours
    def __init__(self, num_vertices):
        self.edges = [None] * num_vertices
        self.num_edges = 0
        self.num_vertices = num_vertices


def insert_helper(adj_list, dest):
    if not adj_list:
        adj_list = AdjNode(dest)
    else:
        curr = adj_list
        while curr.next != None:
            curr = curr.next
        curr.next = AdjNode(dest) 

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

    return helper(g, u,v) and helper(g, v, u)
    

        

def insert_edge(g, u, v):
    # check if the edge already exists

    # todo: check for adjacency
    if not is_adjacent(g, u, v):
        g.edges[u] = insert_helper(g.edges[u], v)
        g.edges[v] = insert_helper(g.edges[v], u)
        g.num_edges += 1
    
# num_vertices
# num_edges
def delete_edge(g, u, v):
    pass