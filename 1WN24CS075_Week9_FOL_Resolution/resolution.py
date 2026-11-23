# Week 9: First Order Logic - proving a query by Resolution
#
# Case study (lab PPT):
#   a. John likes all kind of food.
#   b. Apple and vegetables are food.
#   c. Anything anyone eats and not killed is food.
#   d. Anil eats peanuts and still alive.
#   e. Harry eats everything that Anil eats.
#   f. Anyone who is alive implies not killed.
#   g. Anyone who is not killed implies alive.
#   Prove: John likes peanuts.
#
# Steps: (1) write the sentences in FOL, (2) convert them to CNF clauses,
# (3) add the NEGATION of the goal, (4) repeatedly resolve two clauses that
# contain complementary literals (after unifying them). Deriving the empty
# clause is a contradiction, so the original goal must be true.
#
# Notation: variables lowercase, constants Capitalised, "~" means NOT.

USN = "1WN24CS075"

FOL = [
    "a. forall x: Food(x) => Likes(John, x)",
    "b. Food(Apple) ^ Food(Vegetables)",
    "c. forall x,y: Eats(x, y) ^ ~Killed(x) => Food(y)",
    "d. Eats(Anil, Peanuts) ^ Alive(Anil)",
    "e. forall x: Eats(Anil, x) => Eats(Harry, x)",
    "f. forall x: Alive(x) => ~Killed(x)",
    "g. forall x: ~Killed(x) => Alive(x)",
]

# CNF clauses: each clause is a list of literals (positive?, predicate, args...)
KB = [
    ("a", [(False, "Food", "x"), (True, "Likes", "John", "x")]),
    ("b", [(True, "Food", "Apple")]),
    ("b", [(True, "Food", "Vegetables")]),
    ("c", [(False, "Eats", "y", "z"), (True, "Killed", "y"), (True, "Food", "z")]),
    ("d", [(True, "Eats", "Anil", "Peanuts")]),
    ("d", [(True, "Alive", "Anil")]),
    ("e", [(False, "Eats", "Anil", "w"), (True, "Eats", "Harry", "w")]),
    ("f", [(False, "Alive", "k"), (False, "Killed", "k")]),
    ("g", [(True, "Killed", "g"), (True, "Alive", "g")]),
]
GOAL = (True, "Likes", "John", "Peanuts")


def is_var(t):
    return t[0].islower()


def show_term(t):
    """Print a renamed variable (e.g. y3) with its original name (y)."""
    return t.rstrip("0123456789") if is_var(t) else t


def lit_text(lit):
    sign = "" if lit[0] else "~"
    return f"{sign}{lit[1]}({', '.join(show_term(a) for a in lit[2:])})"


def clause_text(clause):
    return " v ".join(lit_text(l) for l in clause) if clause else "{}  (empty clause)"


def resolve_term(t, theta):
    while is_var(t) and t in theta:
        t = theta[t]
    return t


def unify_args(a, b, theta):
    theta = dict(theta)
    for x, y in zip(a, b):
        x, y = resolve_term(x, theta), resolve_term(y, theta)
        if x == y:
            continue
        if is_var(x):
            theta[x] = y
        elif is_var(y):
            theta[y] = x
        else:
            return None
    return theta


def apply(theta, lit):
    return (lit[0], lit[1], *(resolve_term(a, theta) for a in lit[2:]))


def rename(clause, suffix):
    """Standardise apart: give the clause's variables fresh names."""
    return [(l[0], l[1], *(a + suffix if is_var(a) else a for a in l[2:])) for l in clause]


def resolvents(c1, c2):
    for i, l1 in enumerate(c1):
        for j, l2 in enumerate(c2):
            if l1[0] != l2[0] and l1[1] == l2[1] and len(l1) == len(l2):
                theta = unify_args(l1[2:], l2[2:], {})
                if theta is not None:
                    rest = [apply(theta, l) for k, l in enumerate(c1) if k != i] + \
                           [apply(theta, l) for k, l in enumerate(c2) if k != j]
                    unique = []
                    for l in rest:
                        if l not in unique:
                            unique.append(l)
                    yield unique, theta


def canonical(clause):
    """Clause text with variables renamed in order, to detect duplicates."""
    names = {}
    out = []
    for l in sorted(clause, key=lit_text):
        args = []
        for a in l[2:]:
            if is_var(a):
                names.setdefault(a, f"v{len(names)}")
                a = names[a]
            args.append(a)
        out.append((l[0], l[1], *args))
    return tuple(out)


def resolution(kb, goal, max_rounds=10):
    clauses = [(label, c) for label, c in kb]
    negated = [(not goal[0], *goal[1:])]
    clauses.append(("negated goal", negated))
    parents = {}
    support = [len(clauses) - 1]          # set of support: negated goal + its descendants
    seen = {canonical(c) for _, c in clauses}
    for _ in range(max_rounds):
        new_support = []
        for s in support:
            for k in range(len(clauses)):
                if k == s:
                    continue
                c1 = clauses[s][1]
                c2 = rename(clauses[k][1], f"{k}")
                for res, theta in resolvents(c1, c2):
                    key = canonical(res)
                    if key in seen:
                        continue
                    seen.add(key)
                    clauses.append(("resolvent", res))
                    idx = len(clauses) - 1
                    parents[idx] = (s, k, theta)
                    if not res:
                        return clauses, parents, idx
                    new_support.append(idx)
        if not new_support:
            break
        support = new_support
    return clauses, parents, None


def main():
    print(f"USN: {USN}")
    print("FOL representation:")
    for s in FOL:
        print("  " + s)
    print("  Goal: Likes(John, Peanuts)\n")

    print("CNF clauses (with the negated goal added):")
    for i, (label, c) in enumerate(KB, 1):
        print(f"  [{i:2d}] {clause_text(c):45} from {label}")
    print(f"  [{len(KB) + 1:2d}] {'~Likes(John, Peanuts)':45} negated goal\n")

    clauses, parents, empty = resolution(KB, GOAL)
    if empty is None:
        print("Empty clause not derived: goal cannot be proved.")
        return

    steps = []
    def collect(i):
        if i in parents:
            a, b, theta = parents[i]
            collect(a)
            collect(b)
            if i not in steps:
                steps.append(i)
    collect(empty)

    number = {i: i + 1 for i in range(len(KB) + 1)}
    print("Resolution proof:")
    for n, i in enumerate(steps, len(KB) + 2):
        number[i] = n
        a, b, theta = parents[i]
        binding = ", ".join(f"{show_term(v)}/{show_term(t)}" for v, t in theta.items())
        print(f"  [{n:2d}] resolve [{number[a]}] and [{number[b]}]  with {{{binding}}}")
        print(f"       => {clause_text(clauses[i][1])}")
    print(f"\nThe empty clause was derived ({len(clauses) - len(KB) - 1} resolvents generated),")
    print("so the negated goal contradicts the KB.  Hence John likes peanuts.  PROVED")


if __name__ == "__main__":
    main()
