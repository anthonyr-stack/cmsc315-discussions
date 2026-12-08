
"""
===========================================================
UNIT 8 DISCUSSION: BREADTH-FIRST SEARCH (BFS)
===========================================================

STUDENT INSTRUCTIONS:

This assignment is designed to help you understand how graphs
are traversed using Breadth-First Search (BFS) and how this
applies to real-world systems (e.g., networks, routes,
social connections).

===========================================================
"""

from collections import deque


def bfs(graph, start):
    """
    TODO (Student):
    Implement Breadth-First Search (BFS).

    Requirements:
    - Use a queue to manage traversal order.
    - Track visited nodes to prevent revisiting nodes.
    - Visit nodes level by level.
    - Return the order in which nodes were visited.

    Add comments explaining:
    - Why a queue is used.
    - Why neighbors are added to the queue.
    - How BFS differs from depth-first traversal.
    """

    # Handle empty graphs and missing starting nodes.
    if not graph or start not in graph:
        return []

    # A set prevents nodes from being visited multiple times.
    visited = {start}

    # A queue follows FIFO, allowing BFS to visit nodes
    # level by level.
    queue = deque([start])

    # Store the order in which nodes are visited.
    traversal_order = []

    while queue:
        # Remove the first node from the queue.
        current = queue.popleft()

        traversal_order.append(current)

        # Add unvisited neighbors to the queue so they
        # can be explored after the current level.
        for neighbor in graph.get(current, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    # Unlike DFS, which explores one branch deeply,
    # BFS explores nearby nodes before moving deeper.
    return traversal_order


def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")

    # ===============================
    # TODO (Student): CREATE A GRAPH
    # ===============================
    #
    # Requirements:
    # 1. Create a graph using an adjacency list.
    # 2. Include at least 6 nodes.
    # 3. Include multiple connections between nodes.
    # 4. Clearly display the graph structure.
    # 5. Use comments to explain what the nodes and edges represent.

    # The nodes represent movie genres on a streaming platform.
    # The edges represent relationships between similar genres.
    graph = {
        "Action": ["Adventure", "Thriller"],
        "Adventure": ["Action", "Fantasy"],
        "Thriller": ["Action", "Mystery"],
        "Fantasy": ["Adventure", "Science Fiction"],
        "Mystery": ["Thriller", "Drama"],
        "Science Fiction": ["Fantasy"],
        "Drama": ["Mystery"]
    }

    print("\n=== GRAPH STRUCTURE ===")

    # Display each node and its neighboring nodes.
    for node, neighbors in graph.items():
        print(f"{node}: {neighbors}")

    # ===============================
    # TODO (Student): BFS TRAVERSAL
    # ===============================
    #
    # Requirements:
    # 1. Select a starting node.
    # 2. Perform BFS traversal.
    # 3. Display the traversal order.
    # 4. Use comments to explain how BFS visits nodes level by level.
    # 5. Add at least one additional node or edge
    #    and demonstrate the updated traversal.

    print("\n=== BFS TRAVERSAL ===")

    # Begin traversal from the Action genre.
    start = "Action"

    # BFS visits immediate connections before exploring
    # genres that are farther away from the starting node.
    result = bfs(graph, start)

    print("Starting node:", start)
    print("Original traversal:", result)

    # Add a new genre and connect it to Action.
    # Both adjacency lists are updated because the
    # graph represents undirected relationships.
    graph["Comedy"] = ["Action"]
    graph["Action"].append("Comedy")

    print("\nAdded new node: Comedy")
    print("Added new edge: Action - Comedy")

    # Display the updated graph structure.
    print("\nUpdated graph structure:")

    for node, neighbors in graph.items():
        print(f"{node}: {neighbors}")

    # Perform BFS again to demonstrate how the new
    # connection changes the traversal order.
    updated_result = bfs(graph, start)

    print("\nUpdated traversal:", updated_result)

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Start from a different node
    # - Use a disconnected graph
    # - Handle a missing start node safely
    # - Graph containing only one node
    # - Empty graph
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")

    # Edge Case 1: Missing starting node.
    # An empty list is returned instead of causing an error.
    print("\nTest 1: Missing starting node")
    print("Result:", bfs(graph, "Horror"))
    print("Explanation: The starting node does not exist.")

    # Edge Case 2: Empty graph.
    # There are no nodes available to visit.
    print("\nTest 2: Empty graph")
    print("Result:", bfs({}, "Action"))
    print("Explanation: The graph contains no nodes.")

    # Edge Case 3: Graph containing only one node.
    # BFS visits the starting node and then stops.
    print("\nTest 3: Single-node graph")
    single_graph = {"Action": []}
    print("Result:", bfs(single_graph, "Action"))
    print("Explanation: Only the starting node is visited.")

    # Edge Case 4: Disconnected graph.
    # BFS only visits nodes reachable from the starting node.
    print("\nTest 4: Disconnected graph")

    disconnected_graph = {
        "Action": ["Adventure"],
        "Adventure": ["Action"],
        "Comedy": ["Drama"],
        "Drama": ["Comedy"]
    }

    print("Result:", bfs(disconnected_graph, "Action"))
    print("Explanation: Unreachable nodes are not visited.")

    # Edge Case 5: Different starting node.
    # Changing the starting node changes the traversal order.
    print("\nTest 5: Different starting node")
    print("Result:", bfs(graph, "Drama"))
    print("Explanation: BFS begins from a different location.")


if __name__ == "__main__":
    main()
