# Drone Pathfinding Simulation in Warehouse

A real-time simulation of an autonomous drone navigating a warehouse environment using the **A\* pathfinding algorithm**. The drone dynamically avoids both static obstacles (shelves, walls) and moving obstacles (warehouse workers) while reaching designated target locations.

Built with **Python** and **Pygame** for visualization.

![Python](https://img.shields.io/badge/Python-3.8+-blue?logo=python&logoColor=white)
![Pygame](https://img.shields.io/badge/Pygame-2.0+-green?logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-Array%20Grid-orange?logo=numpy&logoColor=white)

---

## Features

- **A\* Pathfinding** &mdash; Optimal path computation with Euclidean distance heuristic supporting 8-directional movement (cardinal + diagonal)
- **Dynamic Obstacle Avoidance** &mdash; Real-time path recalculation when moving obstacles (workers) block the drone's path
- **Static Obstacles** &mdash; Randomly placed warehouse obstacles that the drone navigates around
- **Moving Workers** &mdash; Simulated warehouse workers that move randomly across the grid, creating a dynamic environment
- **Priority-Based Targets** &mdash; Target locations with configurable priority levels
- **Real-Time Visualization** &mdash; Color-coded Pygame grid showing the drone, obstacles, workers, and targets

## How It Works

```
┌─────────────────────────────────────────┐
│  Warehouse Grid (20x20)                 │
│                                         │
│  ██ = Static Obstacle (yellow)          │
│  ▓▓ = Moving Worker (orange)            │
│  ●  = Drone (blue)                      │
│  ✕  = Target (red/blue by priority)     │
│                                         │
│  Drone uses A* to find optimal path     │
│  → Recalculates if worker blocks path   │
│  → Moves step-by-step toward target     │
└─────────────────────────────────────────┘
```

1. A **20x20 grid** represents the warehouse floor
2. **Static obstacles** are randomly placed to simulate shelves/walls
3. **Moving workers** walk randomly, changing position every few frames
4. The **drone** computes a path using A\* from its position to the target
5. If a worker or obstacle appears on the path, the drone **recalculates** in real-time
6. Once a target is reached, the drone moves to the next one based on priority

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Language | Python 3.8+ |
| Visualization | Pygame |
| Grid Representation | NumPy 2D Array |
| Pathfinding | A\* Search Algorithm |
| Data Structures | Priority Queue (heapq) |

## Project Structure

```
├── main.py              # Simulation loop, rendering, and game logic
├── drone.py             # Drone agent with path-following movement
├── warehouse.py         # Grid-based warehouse environment using NumPy
├── pathfinding.py       # A* search algorithm implementation
├── moving_obstacle.py   # Dynamic obstacle (worker) management
├── requirements.txt     # Python dependencies
└── README.md
```

## Installation

```bash
# Clone the repository
git clone https://github.com/Manish-korde/Drone-pathfinding-simulation-in-warehouse.git
cd Drone-pathfinding-simulation-in-warehouse

# Install dependencies
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

The simulation window opens showing the drone (blue) navigating toward the target (red) while avoiding yellow static obstacles and orange moving workers.

## Algorithm Details

### A\* Search
- **Heuristic**: Euclidean distance to the goal
- **Movement**: 8-directional (up, down, left, right + diagonals)
- **Obstacle handling**: Checks both static grid obstacles and dynamic worker positions
- **Path reconstruction**: Backtraces from goal to start using a parent map

### Dynamic Replanning
When the drone detects a moving worker on its current path, it triggers a full A\* recalculation from its current position, ensuring collision-free navigation in real time.

## License

This project is open source and available under the [MIT License](LICENSE).
