from typing import List, Tuple
from models import Parcel


def knapsack_dp_box_filling(
    parcels: List[Parcel], capacity: int
) -> Tuple[int, List[Parcel], List[List[int]]]:
    """
    Solves 0/1 Knapsack with Dynamic Programming to maximize priority
    within `capacity` for a single trip.
    """
    n = len(parcels)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        w = parcels[i - 1].weight
        val = parcels[i - 1].priority
        for cap in range(capacity + 1):
            best = dp[i - 1][cap]
            if w <= cap:
                best = max(best, dp[i - 1][cap - w] + val)
            dp[i][cap] = best

    selected: List[Parcel] = []
    rem_cap = capacity
    for i in range(n, 0, -1):
        if dp[i][rem_cap] != dp[i - 1][rem_cap]:
            parcel = parcels[i - 1]
            selected.append(parcel)
            rem_cap -= parcel.weight

    selected.reverse()
    return dp[n][capacity], selected, dp


def print_dp_table(parcels: List[Parcel], dp: List[List[int]], max_cols: int = 16):
    cols = min(len(dp[0]), max_cols)
    header = "Item\\Cap | " + " ".join(f"{c:3d}" for c in range(cols))
    print(header)
    print("-" * len(header))
    for i, row in enumerate(dp):
        label = "Base    " if i == 0 else f"{parcels[i-1].parcel_id:8s}"
        print(f"{label} | " + " ".join(f"{row[c]:3d}" for c in range(cols)))
    if len(dp[0]) > max_cols:
        print(f"... (showing first {max_cols} of {len(dp[0])} capacity columns)")