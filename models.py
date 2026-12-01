from dataclasses import dataclass
from typing import Dict, List, Tuple


@dataclass
class Parcel:
    parcel_id: str
    destination: str
    weight: int       # Capacity unit (e.g., kg or volume units)
    priority: int     # Higher value = higher priority
    deadline_hr: int  # Delivery deadline in hours (smaller = more urgent)


class DeliveryGraph:
    """Weighted graph representing depot, hubs, and delivery points."""

    def __init__(self):
        self.adj: Dict[str, List[Tuple[str, float]]] = {}

    def add_edge(self, u: str, v: str, distance: float, bidirectional: bool = True):
        self.adj.setdefault(u, []).append((v, distance))
        self.adj.setdefault(v, [])
        if bidirectional:
            self.adj[v].append((u, distance))

    def nodes(self) -> List[str]:
        return list(self.adj.keys())