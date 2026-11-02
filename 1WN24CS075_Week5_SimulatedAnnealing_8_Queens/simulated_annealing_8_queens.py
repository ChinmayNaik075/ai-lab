# Week 5: Simulated Annealing for the 8-Queens problem
#
# State     : state[i] = row of the queen in column i (one queen per column).
# Cost      : number of pairs of queens attacking each other.
# Neighbour : move one randomly chosen queen to a different row in its column.
#
# Algorithm (as given in the lab PPT):
#   current <- initial state, T <- large positive value
#   while T > 0:
#       next  <- random neighbour of current
#       dE    <- cost(current) - cost(next)
#       if dE > 0: current <- next                      (better: always accept)
#       else:      current <- next with probability e^(dE / T)   (worse: sometimes)
#       decrease T
#   return current
# Accepting some worse moves while T is high lets the search escape local
# minima; as T falls it behaves more and more like hill climbing.

import math
import random

USN = "1WN24CS075"
N = 8


def cost(state):
    attacks = 0
    for i in range(N):
        for j in range(i + 1, N):
            if state[i] == state[j] or abs(state[i] - state[j]) == j - i:
                attacks += 1
    return attacks


def random_neighbour(state, rng):
    s = list(state)
    col = rng.randrange(N)
    s[col] = rng.choice([r for r in range(N) if r != s[col]])
    return s


def simulated_annealing(initial, rng, t_start=10.0, cooling=0.995, t_min=1e-3):
    current, current_cost = list(initial), cost(initial)
    t = t_start
    iteration = 0
    while t > t_min and current_cost > 0:
        iteration += 1
        nxt = random_neighbour(current, rng)
        next_cost = cost(nxt)
        delta = current_cost - next_cost
        if delta > 0 or rng.random() < math.exp(delta / t):
            current, current_cost = nxt, next_cost
        if iteration % 100 == 0:
            print(f"  iter {iteration:4d}  T = {t:7.4f}  cost = {current_cost}")
        t *= cooling
    return current, current_cost, iteration


def show(state):
    for row in range(N):
        print("   " + " ".join("Q" if state[col] == row else "." for col in range(N)))


def main():
    print(f"USN: {USN}")
    rng = random.Random(75)
    initial = [rng.randrange(N) for _ in range(N)]
    print(f"Initial state: {initial}  cost = {cost(initial)}")
    show(initial)
    print("\nRunning simulated annealing (T0 = 10, T <- 0.995 * T):")
    final, final_cost, iterations = simulated_annealing(initial, rng)
    print(f"\nStopped after {iterations} iterations.")
    print(f"Final state: {final}  cost = {final_cost}")
    show(final)
    print("Solution found!" if final_cost == 0 else "No solution (local minimum).")


if __name__ == "__main__":
    main()
