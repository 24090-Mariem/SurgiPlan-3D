import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap


def create_grid():
    """Create a 20x20 grid (0 = free, 1 = wall). Return grid, start, goal."""
    grid = np.zeros((20, 20), dtype=int)

    # Walls
    grid[5, 2:15] = 1
    grid[10:18, 12] = 1
    grid[14, 3:10] = 1

    # Start and goal: (row, column)
    start = (2, 2)
    goal = (17, 17)

    assert grid[start] == 0, "Start is on a wall!"
    assert grid[goal] == 0, "Goal is on a wall!"

    return grid, start, goal


def show_grid(grid, start, goal, path=None, title="Grid 20 x 20", filename="grille.png"):
    """Draw the grid, the start, the goal and (optionally) a path. Save it as an image."""
    rows, cols = grid.shape

    plt.figure(figsize=(6, 6))
    plt.imshow(grid, cmap=ListedColormap(["white", "black"]), vmin=0, vmax=1)

    # Path (only if one is given)
    if path:
        xs = [c for r, c in path]
        ys = [r for r, c in path]
        plt.plot(xs, ys, color="turquoise", linewidth=3, label="Path")

    # Start and goal (scatter takes x = column, y = row)
    plt.scatter(start[1], start[0], c="green", s=150, label="Start", zorder=3)
    plt.scatter(goal[1], goal[0], c="red", s=150, label="Goal", zorder=3)

    # Grid lines on the cell borders
    plt.xticks(np.arange(-0.5, cols, 1), [])
    plt.yticks(np.arange(-0.5, rows, 1), [])
    plt.grid(color="gray", linewidth=0.5)

    plt.legend(loc="upper left", bbox_to_anchor=(1, 1))
    plt.title(title)
    plt.savefig(filename, dpi=100, bbox_inches="tight")
    plt.show()


if __name__ == "__main__":
    grid, start, goal = create_grid()
    print("Shape:", grid.shape)
    print("Walls:", grid.sum())
    print("Start:", start, "Goal:", goal)

    # 1) The grid alone (the Task 1 deliverable)
    show_grid(grid, start, goal)

    # 2) A fake path, just to test that path drawing works
    fake_path = [(2, c) for c in range(2, 18)] + [(r, 17) for r in range(3, 18)]
    show_grid(grid, start, goal, path=fake_path, title="Test path", filename="test_path.png")