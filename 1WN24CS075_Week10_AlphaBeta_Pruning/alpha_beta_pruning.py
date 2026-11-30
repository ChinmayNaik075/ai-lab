# Week 10: Alpha-Beta Pruning
#
# alpha = best (highest) value MAX can guarantee so far on the path
# beta  = best (lowest)  value MIN can guarantee so far on the path
# At a MAX node: value = max(children); update alpha; if alpha >= beta, the
#                remaining children cannot change the result -> prune them.
# At a MIN node: value = min(children); update beta;  if alpha >= beta, prune.
#
# Game tree from the lab PPT (root is MAX, then MIN, then MAX, then leaves):
#                       A (MAX)
#             B (MIN)              C (MIN)
#        D (MAX)  E (MAX)     F (MAX)  G (MAX)
#        10  9    14  18      5   4    50  3

import math

USN = "1WN24CS075"

TREE = {
    "A": ["B", "C"],
    "B": ["D", "E"], "C": ["F", "G"],
    "D": [10, 9], "E": [14, 18], "F": [5, 4], "G": [50, 3],
}


def fmt(v):
    return "+inf" if v == math.inf else "-inf" if v == -math.inf else str(v)


def leaves_under(node):
    if not isinstance(node, str):
        return [node]
    return [leaf for child in TREE[node] for leaf in leaves_under(child)]


def alpha_beta(node, alpha, beta, maximizing, depth, pruned):
    pad = "    " * depth
    if not isinstance(node, str):                   # leaf
        print(f"{pad}leaf {node}")
        return node
    kind = "MAX" if maximizing else "MIN"
    print(f"{pad}{node} ({kind}) entered with alpha={fmt(alpha)}, beta={fmt(beta)}")
    value = -math.inf if maximizing else math.inf
    children = TREE[node]
    for i, child in enumerate(children):
        result = alpha_beta(child, alpha, beta, not maximizing, depth + 1, pruned)
        if maximizing:
            value = max(value, result)
            alpha = max(alpha, value)
        else:
            value = min(value, result)
            beta = min(beta, value)
        print(f"{pad}{node} ({kind}) value={fmt(value)}  alpha={fmt(alpha)}, beta={fmt(beta)}")
        if alpha >= beta and i < len(children) - 1:
            skipped = children[i + 1:]
            names = ", ".join(str(c) if not isinstance(c, str)
                              else f"{c} (leaves {leaves_under(c)})" for c in skipped)
            print(f"{pad}  alpha >= beta -> PRUNE {names}")
            pruned.extend(skipped)
            break
    print(f"{pad}{node} returns {fmt(value)}")
    return value


def main():
    print(f"USN: {USN}")
    print("Game tree: A(MAX) -> B, C (MIN) -> D, E, F, G (MAX) -> leaves")
    print("Leaves: D:[10, 9]  E:[14, 18]  F:[5, 4]  G:[50, 3]\n")
    pruned = []
    value = alpha_beta("A", -math.inf, math.inf, True, 0, pruned)
    print(f"\nValue of root MAX node A = {value}")
    print("Pruned (not explored):", ", ".join(
        f"subtree {p} {leaves_under(p)}" if isinstance(p, str) else f"leaf {p}" for p in pruned))


if __name__ == "__main__":
    main()
