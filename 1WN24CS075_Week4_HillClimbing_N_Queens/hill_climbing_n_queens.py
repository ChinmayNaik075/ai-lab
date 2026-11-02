# Week 4: Hill Climbing search for the N-Queens problem (shown for N = 4)
#
# State      : x0..x(N-1), where xi is the row of the queen in column i
#              (one queen per column, rows form a permutation).
# Neighbour  : swap the row positions of two queens.
# Cost       : number of pairs of queens attacking each other (same row or
#              same diagonal; columns never clash because of the encoding).
# Goal       : cost = 0.
#
# Steepest-ascent hill climbing: look at every neighbour, move to the one with
# the lowest cost, and stop when no neighbour is better than the current state.
# If it stops at a local minimum (cost > 0), restart from a random state.

import random

USN = "1WN24CS075"


def cost(state):
    n = len(state)
    attacks = 0
    for i in range(n):
        for j in range(i + 1, n):
            if state[i] == state[j] or abs(state[i] - state[j]) == j - i:
                attacks += 1
    return attacks


def neighbours(state):
    n = len(state)
    for i in range(n):
        for j in range(i + 1, n):
            s = list(state)
            s[i], s[j] = s[j], s[i]
            yield (i, j), s


def show(state):
    n = len(state)
    for row in range(n):
        print("   " + " ".join("Q" if state[col] == row else "." for col in range(n)))


def hill_climb(state):
    step = 0
    while True:
        current_cost = cost(state)
        print(f"\nStep {step}: current state {state}, cost = {current_cost}")
        show(state)
        if current_cost == 0:
            return state, True
        best, best_cost = None, current_cost
        print("  Neighbours:")
        for (i, j), nb in neighbours(state):
            c = cost(nb)
            print(f"    swap x{i},x{j} -> {nb}  cost = {c}")
            if c < best_cost:
                best, best_cost = nb, c
        if best is None:
            print("  No neighbour is better -> stuck at a local minimum.")
            return state, False
        print(f"  Move to {best} (cost {current_cost} -> {best_cost})")
        state = best
        step += 1


def main():
    print(f"USN: {USN}")
    n = 4
    state = [3, 1, 2, 0]           # initial configuration
    rng = random.Random(75)
    attempt = 1
    while True:
        print(f"\n===== Attempt {attempt}: initial state {state} =====")
        final, solved = hill_climb(state)
        if solved:
            break
        attempt += 1
        state = rng.sample(range(n), n)   # random restart
        print(f"Random restart with {state}")
    print(f"\nGoal reached: {final} (cost 0) after {attempt} attempt(s).")


if __name__ == "__main__":
    main()
