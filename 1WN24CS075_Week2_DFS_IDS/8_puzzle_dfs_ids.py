# Week 2: 8-puzzle problem using
#   (i)  Depth First Search (DFS)
#   (ii) Iterative Deepening Search (IDS)
#
# A state is a tuple of 9 numbers read row by row; 0 is the blank.
# A move slides the blank Up / Down / Left / Right.
#
# DFS  : always expands the deepest node first (stack, LIFO). It finds *a*
#        solution but not necessarily the shortest one. A depth bound stops it
#        from wandering down very long paths.
# IDS  : runs depth-limited DFS with limit 0, 1, 2, ... until the goal is
#        found, so it finds the shortest solution while using DFS-like memory.
#        Inside one iteration a state is not expanded again if it was already
#        reached at the same or a smaller depth (it cannot lead anywhere new).

USN = "1WN24CS075"

START = (5, 4, 0,
         6, 1, 8,
         7, 3, 2)
GOAL = (0, 1, 2,
        3, 4, 5,
        6, 7, 8)

DIRECTIONS = [("Up", -1, 0), ("Down", 1, 0), ("Left", 0, -1), ("Right", 0, 1)]


def neighbours(state):
    """Yield (move, next_state) for every legal slide of the blank."""
    i = state.index(0)
    r, c = divmod(i, 3)
    for move, dr, dc in DIRECTIONS:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            j = nr * 3 + nc
            s = list(state)
            s[i], s[j] = s[j], s[i]
            yield move, tuple(s)


def dfs(start, goal, max_depth):
    stack = [(start, [])]            # (state, list of (move, state) taken so far)
    best_depth = {start: 0}
    expanded = 0
    while stack:
        state, path = stack.pop()    # LIFO -> deepest node first
        if state == goal:
            return path, expanded
        if len(path) == max_depth:
            continue
        expanded += 1
        for move, nxt in reversed(list(neighbours(state))):
            depth = len(path) + 1
            if depth < best_depth.get(nxt, max_depth + 1):
                best_depth[nxt] = depth
                stack.append((nxt, path + [(move, nxt)]))
    return None, expanded


def depth_limited(state, goal, limit, path, reached, counter):
    if state == goal:
        return path
    if limit == 0:
        return None
    counter[0] += 1
    for move, nxt in neighbours(state):
        depth = len(path) + 1
        if reached.get(nxt, depth + 1) <= depth:
            continue
        reached[nxt] = depth
        found = depth_limited(nxt, goal, limit - 1, path + [(move, nxt)], reached, counter)
        if found is not None:
            return found
    return None


def ids(start, goal, max_limit):
    total = 0
    counts = []
    found = None
    for limit in range(max_limit + 1):
        counter = [0]
        found = depth_limited(start, goal, limit, [], {start: 0}, counter)
        total += counter[0]
        counts.append(f"L{limit}={counter[0]}")
        if found is not None:
            break
    print("Nodes expanded for each depth limit L:")
    for k in range(0, len(counts), 7):
        print("  " + "  ".join(counts[k:k + 7]))
    return found, total


def print_boards(states, labels, per_row=6):
    """Print several 3x3 boards side by side."""
    for k in range(0, len(states), per_row):
        chunk = list(zip(labels[k:k + per_row], states[k:k + per_row]))
        print("   ".join(f"{lab:^7}" for lab, _ in chunk))
        for r in range(3):
            print("   ".join(
                " ".join(str(x) if x else "_" for x in s[3 * r:3 * r + 3]).center(7)
                for _, s in chunk))
        print()


def report(name, path, expanded, boards=False):
    if path is None:
        print(f"{name}: no solution found")
        return
    print(f"{name}: solution found with {len(path)} moves, {expanded} nodes expanded")
    moves = [m[0] for m, _ in path]          # U / D / L / R
    print("Moves (U=Up D=Down L=Left R=Right):", " ".join(moves))
    if boards:
        print()
        print_boards([START] + [s for _, s in path],
                     ["Start"] + [f"{i}.{m[0]}" for i, (m, _) in enumerate(path, 1)], per_row=9)


def main():
    print(f"USN: {USN}")
    print("Initial state and goal state:")
    print_boards([START, GOAL], ["Start", "Goal"])

    print("=== (i) Depth First Search (depth bound 30) ===")
    path, expanded = dfs(START, GOAL, max_depth=30)
    report("DFS", path, expanded)

    print("\n=== (ii) Iterative Deepening Search ===")
    path, expanded = ids(START, GOAL, max_limit=30)
    report("IDS", path, expanded, boards=True)


if __name__ == "__main__":
    main()
