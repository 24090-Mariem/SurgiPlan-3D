import heapq


def heuristic(cell, goal):
    """Manhattan distance: estimate of the distance left from cell to goal."""
    return abs(cell[0] - goal[0]) + abs(cell[1] - goal[1])


def get_neighbors(grid, cell):
    """Return the free neighbors of cell (up, down, left, right)."""
    rows, cols = grid.shape
    r, c = cell
    neighbors = []
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols and grid[nr, nc] == 0:
            neighbors.append((nr, nc))
    return neighbors


def reconstruct_path(came_from, goal):
    """Walk back from goal to start using came_from, then reverse."""
    path = [goal]
    while path[-1] in came_from:
        path.append(came_from[path[-1]])
    path.reverse()
    return path


def astar(grid, start, goal):
    """A* with 4 neighbors. Return (path, visited)."""
    open_heap = [(heuristic(start, goal), heuristic(start, goal), start)]  # (f, h, cell)
    g_cost = {start: 0}
    came_from = {}
    closed = set()

    while open_heap:
        f, h, current = heapq.heappop(open_heap)

        if current in closed:
            continue
        closed.add(current)

        if current == goal:
            return reconstruct_path(came_from, goal), len(closed)

        for neighbor in get_neighbors(grid, current):
            new_g = g_cost[current] + 1
            if neighbor not in g_cost or new_g < g_cost[neighbor]:
                g_cost[neighbor] = new_g
                came_from[neighbor] = current
                h = heuristic(neighbor, goal)
                heapq.heappush(open_heap, (new_g + h, h, neighbor))

    return None, len(closed)


if __name__ == "__main__":
    from grid import create_grid, show_grid

    grid, start, goal = create_grid()
    path, visited = astar(grid, start, goal)

    if path is None:
        print("No path found. Visited cells:", visited)
    else:
        print("Path length:", len(path) - 1, "steps")
        print("Visited cells:", visited)
        show_grid(grid, start, goal, path=path, title="A*", filename="astar.png")