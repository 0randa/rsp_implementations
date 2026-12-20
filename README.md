# Data structure and algorithm implementations

Python implementations of core data structures and graph algorithms, each with its own tests.

| Item | File |
|---|---|
| Linked list | `linked_list/linked_list.py` |
| Binary tree | `binary_tree/binary_tree.py` |
| Adjacency-list graph | `graphs/graph.py` |
| Recursive depth-first search | `graphs/dfs.py` |
| Iterative (while-loop) breadth-first search | `graphs/bfs.py` |
| Prim's minimum spanning tree | `graphs/prims.py` |

Tests sit beside each file as `test_<name>.py`. Dependencies are managed with [uv](https://docs.astral.sh/uv/). Run every test from the repository root with:

```
uv run pytest
```
