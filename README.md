# Intelligent Courier Planning System

An integrated Python prototype that models parcel and delivery-point data, prioritizes shipments, optimizes trip box-filling under weight capacity, computes shortest paths, approximates a delivery tour, and benchmarks runtime performance across dataset sizes.

## Project Structure

- `main.py` — Entry point running the end-to-end courier planning workflow across phases.
- `models.py` — Core data models for parcels, delivery points/nodes, and the weighted delivery graph.
- `sorting.py` — Parcel sorting logic for ordering shipments by priority, deadline, or urgency.
- `knapsack.py` — Dynamic Programming (0/1 Knapsack) box-filling optimizer for a single delivery trip.
- `routing.py` — Graph processing with Dijkstra's shortest-path algorithm and Nearest-Neighbor TSP route approximation.
- `benchmarks.py` — Performance testing across small and large datasets with runtime measurements and optimization notes.
- `README.md` — Project overview, setup, and execution instructions.

## Phases Covered

- **Phase 1 — Courier Problem Design and Planning:** Defines parcel attributes, delivery stops, van capacity, graph format, and how sorting, knapsack, shortest-path, and route planning work together.
- **Phase 2 — Package Prioritization and Box Filling:** Sorts parcels by priority/deadlines and applies Dynamic Programming to select the optimal parcel set for one trip.
- **Phase 3 — Route Maker and Graph Processing:** Builds the customer graph, runs Dijkstra's algorithm for individual shortest paths, prints/displays the graph and route sequence, and applies Nearest-Neighbor TSP for the overall tour.
- **Phase 4 — Performance Testing and Optimization:** Evaluates correctness and runtime on small and larger datasets and documents optimization improvements.
- **Phase 5 — Final Report and Demonstration:** Pairs code and output traces with documentation, runtime comparisons, and submission materials.

## How to Run

1. Open a terminal in the `courier-planner` directory.
2. Ensure Python 3.8+ is installed:
   ```bash
   python --version