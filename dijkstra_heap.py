from __future__ import annotations
from typing import Dict, List, Tuple, Optional, Iterable
import heapq


class Graph:
    """
    Weighted graph implemented as an adjacency list.

    Each vertex maps to a list of (neighbor, weight) pairs.
    Edges can be added as directed or undirected. All edge weights
    must be non-negative for Dijkstra's algorithm to be correct.
    """
    def __init__(self) -> None:
        self.adjacency: Dict[str, List[Tuple[str, float]]] = {}

    def add_vertex(self, vertex: str) -> None:
        if vertex not in self.adjacency:
            self.adjacency[vertex] = []

    def add_edge(self, source: str, target: str, weight: float, directed: bool = False) -> None:
        if weight < 0:
            raise ValueError("Dijkstra's algorithm requires non-negative edge weights.")

        self.add_vertex(source)
        self.add_vertex(target)
        self.adjacency[source].append((target, weight))
        if not directed:
            self.adjacency[target].append((source, weight))

    def vertices(self) -> Iterable[str]:
        return self.adjacency.keys()


def dijkstra_shortest_paths(
    graph: Graph,
    source: str
) -> Tuple[Dict[str, float], Dict[str, Optional[str]]]:
    """
    Compute shortest path distances from 'source' to all other vertices using
    Dijkstra's algorithm with a binary heap (min-priority queue).

    Returns:
        distances: mapping vertex -> shortest distance from source
        parents:   mapping vertex -> predecessor on the shortest path
                   (None for the source)
    """
    distances: Dict[str, float] = {v: float("inf") for v in graph.vertices()}
    parents: Dict[str, Optional[str]] = {v: None for v in graph.vertices()}
    if source not in graph.adjacency:
        raise KeyError(f"Source vertex '{source}' does not exist in the graph.")
    distances[source] = 0.0

    priority_queue: List[Tuple[float, str]] = [(0.0, source)]

    while priority_queue:
        current_distance, current_vertex = heapq.heappop(priority_queue)

        if current_distance > distances[current_vertex]:
            continue

        for neighbor, weight in graph.adjacency[current_vertex]:
            new_distance = current_distance + weight
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                parents[neighbor] = current_vertex
                heapq.heappush(priority_queue, (new_distance, neighbor))

    return distances, parents


def reconstruct_path(parents: Dict[str, Optional[str]], target: str) -> List[str]:
    """
    Reconstruct the shortest path to 'target' using the 'parents' map.
    Returns the path as a list of vertices from source to target.
    If 'target' is unreachable, returns an empty list.
    """
    if target not in parents:
        return []
    path: List[str] = []
    current: Optional[str] = target
    while current is not None:
        path.append(current)
        current = parents[current]
    path.reverse()
    return path


if __name__ == "__main__":
    graph = Graph()
    graph.add_edge("A", "B", 4)
    graph.add_edge("A", "C", 2)
    graph.add_edge("B", "C", 1)
    graph.add_edge("B", "D", 5)
    graph.add_edge("C", "D", 8)
    graph.add_edge("C", "E", 10)
    graph.add_edge("D", "E", 2)
    graph.add_edge("D", "Z", 6)
    graph.add_edge("E", "Z", 3)

    source_vertex = "A"
    distances, parents = dijkstra_shortest_paths(graph, source_vertex)

    print(f"Shortest distances from '{source_vertex}':")
    for vertex in sorted(distances.keys()):
        print(f"  {vertex}: {distances[vertex]}")

    for target in ["D", "Z", "E"]:
        path = reconstruct_path(parents, target)
        if distances[target] == float("inf"):
            print(f"No path from {source_vertex} to {target}.")
        else:
            print(f"Path {source_vertex} -> {target}: {' -> '.join(path)} (distance={distances[target]})")
