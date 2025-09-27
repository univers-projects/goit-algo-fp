from __future__ import annotations
import uuid
from typing import Optional, Dict, List, Tuple
from collections import deque

import networkx as nx
import matplotlib.pyplot as plt


class Node:
    def __init__(self, key: int | str):
        self.left: Optional[Node] = None
        self.right: Optional[Node] = None
        self.value: int | str = key
        self.id: str = str(uuid.uuid4())


def add_edges(graph: nx.DiGraph, node: Optional[Node], pos: Dict[str, Tuple[float, float]],
              x: float = 0.0, y: float = 0.0, layer: int = 1) -> nx.DiGraph:
    """
    Recursively populate the DiGraph with nodes/edges and fill 'pos' with coordinates.
    (Layout: parent at (x, y), children spaced horizontally; top at y=0, downwards negative.)
    """
    if node is None:
        return graph

    graph.add_node(node.id, label=str(node.value))

    if node.left is not None:
        graph.add_edge(node.id, node.left.id)
        left_x = x - 1 / (2 ** layer)
        pos[node.left.id] = (left_x, y - 1)
        add_edges(graph, node.left, pos, x=left_x, y=y - 1, layer=layer + 1)

    if node.right is not None:
        graph.add_edge(node.id, node.right.id)
        right_x = x + 1 / (2 ** layer)
        pos[node.right.id] = (right_x, y - 1)
        add_edges(graph, node.right, pos, x=right_x, y=y - 1, layer=layer + 1)

    return graph


def draw_tree_with_colors(graph: nx.DiGraph,
                          pos: Dict[str, Tuple[float, float]],
                          label_map: Dict[str, str],
                          color_map: Dict[str, str]) -> None:
    """
    Draw the tree using provided color_map (node.id -> '#RRGGBB').
    """
    node_order = list(graph.nodes())
    node_colors = [color_map.get(n, "#cccccc") for n in node_order]
    labels = {n: label_map.get(n, "") for n in node_order}

    plt.clf()
    nx.draw(
        graph,
        pos=pos,
        labels=labels,
        arrows=False,
        node_size=2500,
        node_color=node_colors,
        with_labels=True,
        font_color="black"
    )
    plt.pause(0.8)


def hex_to_rgb(hex_color: str) -> Tuple[int, int, int]:
    hex_color = hex_color.lstrip("#")
    return int(hex_color[0:2], 16), int(hex_color[2:4], 16), int(hex_color[4:6], 16)


def rgb_to_hex(rgb: Tuple[int, int, int]) -> str:
    r, g, b = rgb
    return f"#{max(0, min(255, r)):02x}{max(0, min(255, g)):02x}{max(0, min(255, b)):02x}"


def gradient_colors(n: int,
                    start_hex: str = "#0a1f44",
                    end_hex: str = "#9bd1ff"
                    ) -> List[str]:
    """
    Create a list of n colors from dark (start_hex) to light (end_hex).
    """
    if n <= 0:
        return []
    if n == 1:
        return [end_hex]

    sr, sg, sb = hex_to_rgb(start_hex)
    er, eg, eb = hex_to_rgb(end_hex)
    colors: List[str] = []
    for i in range(n):
        t = i / (n - 1)
        r = int(sr + (er - sr) * t)
        g = int(sg + (eg - sg) * t)
        b = int(sb + (eb - sb) * t)
        colors.append(rgb_to_hex((r, g, b)))
    return colors


def dfs_order_iterative(root: Optional[Node]) -> List[Node]:
    """
    Depth-First Search using a stack (no recursion).
    Left-first order: push right child first, then left child.
    """
    if root is None:
        return []
    order: List[Node] = []
    stack: List[Node] = [root]
    visited: set[str] = set()

    while stack:
        node = stack.pop()
        if node.id in visited:
            continue
        visited.add(node.id)
        order.append(node)

        if node.right is not None:
            stack.append(node.right)
        if node.left is not None:
            stack.append(node.left)

    return order


def bfs_order_iterative(root: Optional[Node]) -> List[Node]:
    """
    Breadth-First Search using a queue (no recursion).
    """
    if root is None:
        return []
    order: List[Node] = []
    q: deque[Node] = deque([root])
    visited: set[str] = set([root.id])

    while q:
        node = q.popleft()
        order.append(node)
        if node.left is not None and node.left.id not in visited:
            visited.add(node.left.id)
            q.append(node.left)
        if node.right is not None and node.right.id not in visited:
            visited.add(node.right.id)
            q.append(node.right)
    return order


def animate_traversal(root: Optional[Node], mode: str = "dfs") -> None:
    """
    Build the NetworkX tree once, then animate node colors according to traversal order.
    mode: "dfs" or "bfs"
    """
    if root is None:
        print("Tree is empty.")
        return

    graph = nx.DiGraph()
    pos: Dict[str, Tuple[float, float]] = {root.id: (0.0, 0.0)}
    add_edges(graph, root, pos)

    label_map = {node_id: data.get("label", "") for node_id, data in graph.nodes(data=True)}

    if mode.lower() == "dfs":
        order = dfs_order_iterative(root)
        title = "DFS (stack, non-recursive)"
    elif mode.lower() == "bfs":
        order = bfs_order_iterative(root)
        title = "BFS (queue, non-recursive)"
    else:
        raise ValueError("mode must be 'dfs' or 'bfs'")

    color_map: Dict[str, str] = {n: "#cccccc" for n in graph.nodes()}
    palette = gradient_colors(len(order), start_hex="#0a1f44", end_hex="#9bd1ff")

    plt.figure(figsize=(8, 5))
    plt.title(title)

    for step, node in enumerate(order):
        color_map[node.id] = palette[step]
        draw_tree_with_colors(graph, pos, label_map, color_map)

    plt.title(f"{title} — complete")
    plt.show()


def build_sample_tree() -> Node:
    """
    Build a small static binary tree:
    """
    root = Node(0)
    root.left = Node(4)
    root.left.left = Node(5)
    root.left.right = Node(10)
    root.right = Node(1)
    root.right.left = Node(3)
    return root


if __name__ == "__main__":
    mode = "bfs"
    tree_root = build_sample_tree()
    animate_traversal(tree_root, mode=mode)

    mode = "dfs"
    tree_root = build_sample_tree()
    animate_traversal(tree_root, mode=mode)
