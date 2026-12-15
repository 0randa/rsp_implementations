# Data structure and algorithm implementations

Python implementations of core data structures and graph algorithms, each with its own tests.

| Item | File |
|---|---|
| Linked list | `linked_list/linked_list.py` |
| Binary tree | `binary_tree/binary_tree.py` |
| Adjacency-list graph | `graphs/graph.py` |
| Recursive depth-first search | `graphs/dfs.py` |
| Iterative (while-loop) breadth-first search | `graphs/bfs.py` |

Tests sit beside each file as `test_<name>.py`. Run one folder's tests from the repository root, for example:

```
python3 -m unittest discover -v -s graphs
```

Or run every folder:

```
for d in linked_list binary_tree graphs; do python3 -m unittest discover -v -s "$d"; done
```
