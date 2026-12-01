from benchmarks import run_benchmarks
from knapsack import knapsack_dp_box_filling, print_dp_table
from models import DeliveryGraph, Parcel
from routing import dijkstra, nearest_neighbor_tsp, reconstruct_path
from sorting import merge_sort_parcels


def main():
    print("=" * 65)
    print("INTELLIGENT COURIER PLANNING SYSTEM - CAPSTONE PROTOTYPE")
    print("=" * 65)

    graph = DeliveryGraph()
    edges = [
        ("Depot", "Hub_A", 4),
        ("Depot", "Hub_B", 7),
        ("Hub_A", "Hub_B", 3),
        ("Hub_A", "Customer_1", 6),
        ("Hub_B", "Customer_1", 2),
        ("Hub_B", "Customer_2", 5),
        ("Customer_1", "Customer_2", 4),
        ("Customer_1", "Customer_3", 8),
        ("Customer_2", "Customer_3", 3),
    ]
    for u, v, dist in edges:
        graph.add_edge(u, v, dist)

    parcels = [
        Parcel("PKG-101", "Customer_1", weight=4, priority=60, deadline_hr=3),
        Parcel("PKG-102", "Customer_2", weight=5, priority=85, deadline_hr=2),
        Parcel("PKG-103", "Customer_3", weight=3, priority=50, deadline_hr=5),
        Parcel("PKG-104", "Customer_1", weight=6, priority=95, deadline_hr=2),
        Parcel("PKG-105", "Customer_2", weight=2, priority=40, deadline_hr=6),
    ]
    van_capacity = 10

    # Phase 2A: Sort parcels
    sorted_parcels = merge_sort_parcels(parcels)
    print("\n[Phase 2A] Prioritized Parcels (by Deadline ASC, Priority DESC):")
    for p in sorted_parcels:
        print(
            f"  - {p.parcel_id} -> {p.destination} | Weight: {p.weight} | "
            f"Priority: {p.priority} | Deadline: {p.deadline_hr}h"
        )

    # Phase 2B: Box filling via 0/1 Knapsack DP
    max_priority, chosen_parcels, dp_table = knapsack_dp_box_filling(
        sorted_parcels, van_capacity
    )
    total_weight = sum(p.weight for p in chosen_parcels)
    print(f"\n[Phase 2B] 0/1 Knapsack Box Filling (Capacity = {van_capacity}):")
    print_dp_table(sorted_parcels, dp_table)
    print(
        f"\nSelected Parcels for Trip ({total_weight}/{van_capacity} weight, "
        f"Max Priority = {max_priority}):"
    )
    for p in chosen_parcels:
        print(
            f"  - {p.parcel_id} ({p.destination}, weight={p.weight}, "
            f"priority={p.priority})"
        )

    # Phase 3: Shortest paths & TSP route
    print("\n[Phase 3] Shortest Paths from 'Depot' (Dijkstra):")
    dists_from_depot, prev_map = dijkstra(graph, "Depot")
    for node in sorted(graph.nodes()):
        if node != "Depot":
            path = reconstruct_path(prev_map, "Depot", node)
            print(
                f"  - To {node:<12}: distance = {dists_from_depot[node]:4.1f} | "
                f"path = {' -> '.join(path)}"
            )

    stop_destinations = [p.destination for p in chosen_parcels]
    route, route_distance = nearest_neighbor_tsp(graph, "Depot", stop_destinations)
    print("\n[Phase 3B] Ordered Delivery Route (Nearest-Neighbor TSP):")
    print(f"  - Route          : {' -> '.join(route)}")
    print(f"  - Total Distance : {route_distance:.1f} units")

    # Phase 4: Benchmarks
    run_benchmarks()


if __name__ == "__main__":
    main()