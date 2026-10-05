# Week 3: A* search on the 8-puzzle
#
#   f(n) = g(n) + h(n)
#   g(n) = depth of the node (number of moves from the start)
#   Case 1: h(n) = number of misplaced tiles (blank not counted)
#   Case 2: h(n) = Manhattan distance (sum of each tile's row + column distance
#                  from its goal position)
#
# A* always expands the open node with the smallest f(n). Both heuristics never
# overestimate the real cost, so A* returns the shortest solution.

import heapq

USN = "1WN24CS075"

START = (2, 8, 3,
         1, 6, 4,
         7, 0, 5)
GOAL = (1, 2, 3,
        8, 0, 4,
        7, 6, 5)

DIRECTIONS = [("Up", -1, 0), ("Down", 1, 0), ("Left", 0, -1), ("Right", 0, 1)]
GOAL_POS = {tile: divmod(i, 3) for i, tile in enumerate(GOAL)}


def misplaced_tiles(state):
    return sum(1 for i, tile in enumerate(state) if tile != 0 and tile != GOAL[i])


def manhattan(state):
    total = 0
    for i, tile in enumerate(state):
        if tile != 0:
            r, c = divmod(i, 3)
            gr, gc = GOAL_POS[tile]
            total += abs(r - gr) + abs(c - gc)
    return total


def neighbours(state):
    i = state.index(0)
    r, c = divmod(i, 3)
    for move, dr, dc in DIRECTIONS:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            j = nr * 3 + nc
            s = list(state)
            s[i], s[j] = s[j], s[i]
            yield move, tuple(s)


def flat(state):
    return " ".join(str(x) if x else "_" for x in state)


def a_star(start, h):
    counter = 0                                    # tie-breaker for equal f
    open_list = [(h(start), 0, counter, start, [])]
    best_g = {start: 0}
    closed = set()
    while open_list:
        f, g, _, state, path = heapq.heappop(open_list)
        if state in closed:
            continue
        closed.add(state)
        print(f"  Expand #{len(closed):2d}: [{flat(state)}]  g={g} h={f - g} f={f}")
        if state == GOAL:
            return path, len(closed)
        for move, nxt in neighbours(state):
            ng = g + 1
            if nxt not in closed and ng < best_g.get(nxt, float("inf")):
                best_g[nxt] = ng
                counter += 1
                heapq.heappush(open_list, (ng + h(nxt), ng, counter, nxt, path + [(move, nxt)]))
    return None, len(closed)


def print_boards(states, labels):
    """Print 3x3 boards side by side with a label above each."""
    print("   ".join(f"{lab:^9}" for lab in labels))
    for r in range(3):
        print("   ".join(" ".join(str(x) if x else "_" for x in s[3 * r:3 * r + 3]).center(9)
                         for s in states))


def solve(title, h):
    print(f"\n=== {title} ===")
    path, expanded = a_star(START, h)
    print(f"Solution found in {len(path)} moves, {expanded} nodes expanded.")
    print("Moves:", " -> ".join(m for m, _ in path))
    states = [START] + [s for _, s in path]
    print_boards(states, [f"f={g}+{h(s)}" for g, s in enumerate(states)])


def main():
    print(f"USN: {USN}")
    print_boards([START, GOAL], ["Initial", "Goal"])
    solve("Case 1: g(n) = depth, h(n) = number of misplaced tiles", misplaced_tiles)
    solve("Case 2: g(n) = depth, h(n) = Manhattan distance", manhattan)


if __name__ == "__main__":
    main()
