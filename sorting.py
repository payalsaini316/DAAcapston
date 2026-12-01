from typing import List
from models import Parcel


def merge_sort_parcels(parcels: List[Parcel]) -> List[Parcel]:
    """
    Sorts parcels by earliest deadline_hr first, breaking ties by higher
    priority, using Merge Sort (O(n log n) time complexity).
    """
    if len(parcels) <= 1:
        return parcels

    mid = len(parcels) // 2
    left = merge_sort_parcels(parcels[:mid])
    right = merge_sort_parcels(parcels[mid:])
    return _merge(left, right)


def _merge(left: List[Parcel], right: List[Parcel]) -> List[Parcel]:
    merged: List[Parcel] = []
    i = j = 0

    while i < len(left) and j < len(right):
        left_first = (left[i].deadline_hr, -left[i].priority) <= (
            right[j].deadline_hr,
            -right[j].priority,
        )
        if left_first:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged