r"""
BFS and DFS: Graph Traversal Algorithms
=======================================
Run:  python bfs_dfs.py

Graph used in the demo (adjacency list):

        A
       / \
      B   C
     / \   \
    D   E---F

-----------------------------------------------------------------
1. BREADTH-FIRST SEARCH (BFS)  -- queue (FIFO)
-----------------------------------------------------------------
Idea: explore level by level (start, its neighbours, their neighbours...).

Algorithm:
    1. Create an empty queue Q and an empty set VISITED.
    2. Add start to VISITED and enqueue start into Q.
    3. While Q is not empty:
         a. Dequeue the front node u.
         b. Process u (e.g. print it).
         c. For each neighbour v of u:
              if v is not in VISITED: add v to VISITED, enqueue v.
    4. Stop when Q is empty.

Trace from A:  A B C D E F
Time O(V + E), space O(V). Finds the fewest-edge path in an
unweighted graph.

-----------------------------------------------------------------
2. DEPTH-FIRST SEARCH (DFS)  -- stack (LIFO) or recursion
-----------------------------------------------------------------
Idea: go as deep as possible down one branch, then backtrack.

Algorithm (recursive):
    DFS(u):
        1. Add u to VISITED.
        2. Process u.
        3. For each neighbour v of u:
             if v is not in VISITED: DFS(v)

Algorithm (iterative):
    1. Create an empty stack S and an empty set VISITED. Push start.
    2. While S is not empty:
         a. Pop the top node u.
         b. If u is not in VISITED: add it, process it, and push its
            unvisited neighbours (in reverse order so the first
            neighbour is explored first).

Trace from A:  A B D E F C
Time O(V + E), space O(V). Does NOT guarantee the shortest path.

-----------------------------------------------------------------
3. BFS vs DFS
-----------------------------------------------------------------
    Structure      : BFS queue          | DFS stack / recursion
    Exploration    : level by level     | deep first, then backtrack
    Shortest path  : yes (unweighted)   | no
    Time           : O(V + E)           | O(V + E)
    Uses           : shortest path,     | cycle detection, topological
                     nearby nodes       | sort, mazes, components
    (V = vertices, E = edges)
"""

from collections import deque


def bfs(graph, start):
    """Visit nodes level by level using a queue (FIFO)."""
    visited = {start}
    queue = deque([start])
    order = []

    while queue:
        node = queue.popleft()          # take from the front
        order.append(node)
        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)  # mark when added, so no duplicates
                queue.append(neighbour)
    return order


def dfs_iterative(graph, start):
    """Go as deep as possible first using a stack (LIFO)."""
    visited = set()
    stack = [start]
    order = []

    while stack:
        node = stack.pop()              # take from the top
        if node not in visited:
            visited.add(node)
            order.append(node)
            # reversed() so neighbours are explored in listed order
            for neighbour in reversed(graph[node]):
                if neighbour not in visited:
                    stack.append(neighbour)
    return order


def dfs_recursive(graph, node, visited=None, order=None):
    """Same idea as dfs_iterative, using the call stack."""
    if visited is None:
        visited, order = set(), []
    visited.add(node)
    order.append(node)
    for neighbour in graph[node]:
        if neighbour not in visited:
            dfs_recursive(graph, neighbour, visited, order)
    return order


def bfs_shortest_path(graph, start, goal):
    """Bonus: BFS finds the path with the fewest edges in an unweighted graph."""
    visited = {start}
    queue = deque([[start]])            # queue of paths

    while queue:
        path = queue.popleft()
        node = path[-1]
        if node == goal:
            return path
        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(path + [neighbour])
    return None                         # no path exists


if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B", "F"],
        "F": ["C", "E"],
    }

    print("Graph (adjacency list):")
    for node, neighbours in graph.items():
        print(f"  {node} -> {neighbours}")

    print("\nBFS from A:           ", " ".join(bfs(graph, "A")))
    print("DFS (iterative) from A:", " ".join(dfs_iterative(graph, "A")))
    print("DFS (recursive) from A:", " ".join(dfs_recursive(graph, "A")))
    print("Shortest path A -> F: ", " -> ".join(bfs_shortest_path(graph, "A", "F")))
