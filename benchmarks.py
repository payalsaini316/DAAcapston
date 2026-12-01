import random
import time
from knapsack import knapsack_dp_box_filling
from models import DeliveryGraph, Parcel
from routing import nearest_neighbor_tsp
from sorting import merge_sort_parcels


def run_benchmarks():
    print("\n" + "=" * 65)
    print("PHASE 4: PERFORMANCE TESTING & RUNTIME COMPARISON")
    print("=" * 65)
    print(
        f"{'Dataset Size (N)':<18} | {'Sort (ms)':<12} | "
        f"{'DP Knapsack (ms)':<18} | {'TSP+Dijkstra (ms)':<18}"
    )
    print("-" * 75)

    for n in [10, 50, 150, 300]:
        rng = random.Random(42 + n)
        nodes = ["Depot"] + [f"Loc_{i}" for i in range(1, n + 1)]
        graph = DeliveryGraph()

        for i in range(1, len(nodes)):
            graph.add_edge(nodes[i - 1], nodes[i], float(rng.randint(2, 20)))
        for _ in range(n * 2):
            u, v = rng.sample(nodes, 2)
            graph.add_edge(u, v, float(rng.randint(3, 30)))

        parcels = [
            Parcel(
                parcel_id=f"P{i:03d}",
                destination=rng.choice(nodes[1:]),
                weight=rng.randint(1, 10),
                priority=rng.randint(10, 100),
                deadline_hr=rng.randint(1, 24),
            )
            for i in range(n)
        ]
        capacity = max(10, n * 3)

        t0 = time.perf_counter()
        sorted_p = merge_sort_parcels(parcels)
        t1 = time.perf_counter()

        _, selected_p, _ = knapsack_dp_box_filling(sorted_p, capacity)
        t2 = time.perf_counter()

        unique_dests = [p.destination for p in selected_p]
        nearest_neighbor_tsp(graph, "Depot", unique_dests)
        t3 = time.perf_counter()

        print(
            f"{n:<18} | {(t1 - t0) * 1000:<12.3f} | "
            f"{(t2 - t1) * 1000:<18.3f} | {(t3 - t2) * 1000:<18.3f}"
        )


if __name__ == "__main__":
    run_benchmarks()