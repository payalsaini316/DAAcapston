import heapq
from typing import Dict, List, Tuple
from models import DeliveryGraph


def dijkstra(graph: DeliveryGraph, start: str) -> Tuple[Dict[str, float], Dict[str, str]]:
    """Computes shortest paths from `start` using a min-heap priority queue."""
    distances: Dict[str, float] = {node: float("inf") for node in graph.nodes()}
    previous: Dict[str, str] = {}
    distances[start] = 0.0

    pq: List[Tuple[float, str]] = [(0.0, start)]
    while pq:
        curr_dist, u = heapq.heappop(pq)
        if curr_dist > distances[u]:
            continue
        for v, weight in graph.adj.get(u, []):
            new_dist = curr_dist + weight
            if new_dist < distances[v]:
                distances[v] = new_dist
                previous[v] = u
                heapq.heappush(pq, (new_dist, v))

    return distances, previous


def reconstruct_path(previous: Dict[str, str], start: str, target: str) -> List[str]:
    if start == target:
        return [start]
    path = []
    curr = target
    while curr in previous:
        path.append(curr)
        curr = previous[curr]
    if curr != start:
        return []
    path.append(start)
    path.reverse()
    return path


def nearest_neighbor_tsp(
    graph: DeliveryGraph, depot: str, targets: List[str]
) -> Tuple[List[str], float]:
    """
    Approximates a delivery tour starting and ending at `depot` across all
    unique `targets` using shortest-path distances from Dijkstra.
    """
    unvisited = set(targets)
    unvisited.discard(depot)

    route = [depot]
    total_distance = 0.0
    current = depot

    relevant_nodes = [depot] + list(unvisited)
    all_dists: Dict[str, Dict[str, float]] = {}
    for node in relevant_nodes:
        dists, _ = dijkstra(graph, node)
        all_dists[node] = dists

    while unvisited:
        next_node = min(
            unvisited,
            key=lambda candidate: all_dists[current].get(candidate, float("inf")),
        )
        step_dist = all_dists[current].get(next_node, float("inf"))
        if step_dist == float("inf"):
            raise ValueError(f"No path from {current} to {next_node}")
        total_distance += step_dist
        route.append(next_node)
        unvisited.remove(next_node)
        current = next_node

    return_dist = all_dists[current].get(depot, float("inf"))
    if return_dist == float("inf"):
        raise ValueError(f"No return path from {current} back to {depot}")
    total_distance += return_dist
    route.append(depot)

    return route, total_distance