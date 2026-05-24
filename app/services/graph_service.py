

from collections import deque


def is_dag(nodes: list, edges: list) -> bool:
    """
    Check whether the directed graph formed by nodes/edges is a DAG
    using Kahn's algorithm (BFS topological sort).
    Returns True if no cycle exists, False otherwise.
    """
    node_ids = {node["id"] for node in nodes}

    # Build adjacency list and in-degree map
    in_degree = {nid: 0 for nid in node_ids}
    adjacency = {nid: [] for nid in node_ids}

    for edge in edges:
        src = edge.get("source")
        tgt = edge.get("target")
        # Only consider edges between known nodes
        if src in node_ids and tgt in node_ids:
            adjacency[src].append(tgt)
            in_degree[tgt] += 1

    # Kahn's algorithm
    queue = deque([nid for nid, deg in in_degree.items() if deg == 0])
    visited_count = 0

    while queue:
        current = queue.popleft()
        visited_count += 1
        for neighbor in adjacency[current]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    # If we visited all nodes, no cycle exists
    return visited_count == len(node_ids)
