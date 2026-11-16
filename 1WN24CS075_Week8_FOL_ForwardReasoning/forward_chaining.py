# Week 8: First Order Logic - proving a query by Forward Chaining
#
# Case study (lab PPT): "As per the law, it is a crime for an American to sell
# weapons to hostile nations. Country A, an enemy of America, has some
# missiles, and all the missiles were sold to it by Robert, who is an American
# citizen."  Prove: Criminal(Robert)
#
# Forward chaining (FOL-FC-ASK): start from the known facts; in every round,
# for each rule find all substitutions theta that make all its premises match
# known facts, and add the instantiated conclusion as a new fact. Stop when the
# query is derived or when a round adds nothing new.
#
# Notation: variables are lowercase (p, q, r, x), constants are Capitalised.

USN = "1WN24CS075"

RULES = [
    ("American(p) ^ Weapon(q) ^ Sells(p,q,r) ^ Hostile(r) => Criminal(p)",
     [("American", "p"), ("Weapon", "q"), ("Sells", "p", "q", "r"), ("Hostile", "r")],
     ("Criminal", "p")),
    ("Missile(x) ^ Owns(A,x) => Sells(Robert,x,A)",
     [("Missile", "x"), ("Owns", "A", "x")],
     ("Sells", "Robert", "x", "A")),
    ("Missile(x) => Weapon(x)",
     [("Missile", "x")],
     ("Weapon", "x")),
    ("Enemy(x,America) => Hostile(x)",
     [("Enemy", "x", "America")],
     ("Hostile", "x")),
]

FACTS = [
    ("Owns", "A", "T1"),           # Country A has some missile T1 (existential instantiation)
    ("Missile", "T1"),
    ("American", "Robert"),
    ("Enemy", "A", "America"),
]

QUERY = ("Criminal", "Robert")


def is_var(t):
    return t[0].islower()


def text(atom):
    return f"{atom[0]}({', '.join(atom[1:])})"


def subst(theta, atom):
    return (atom[0], *(theta.get(a, a) for a in atom[1:]))


def match(pattern, fact, theta):
    """Unify a premise (may contain variables) with a ground fact."""
    if pattern[0] != fact[0] or len(pattern) != len(fact):
        return None
    theta = dict(theta)
    for p, f in zip(pattern[1:], fact[1:]):
        if is_var(p):
            if theta.setdefault(p, f) != f:
                return None
        elif p != f:
            return None
    return theta


def all_matches(premises, facts, theta):
    """Yield every (theta, matched facts) that satisfies all premises."""
    if not premises:
        yield theta, []
        return
    first, rest = premises[0], premises[1:]
    for fact in facts:
        t = match(first, fact, theta)
        if t is not None:
            for t2, used in all_matches(rest, facts, t):
                yield t2, [fact] + used


def forward_chain(facts, rules, query):
    known = list(facts)
    reason = {f: "given fact" for f in facts}
    round_no = 0
    while True:
        round_no += 1
        new = []
        for i, (rule_text, premises, conclusion) in enumerate(rules, 1):
            for theta, used in all_matches(premises, known, {}):
                fact = subst(theta, conclusion)
                if fact not in reason:
                    reason[fact] = (i, theta, used)
                    new.append(fact)
                    binding = ", ".join(f"{v}/{c}" for v, c in theta.items())
                    print(f"  Rule {i} with {{{binding}}}  =>  {text(fact)}")
        if not new:
            print(f"Round {round_no}: nothing new can be inferred.")
            return False, reason
        print(f"Round {round_no} added: {', '.join(text(f) for f in new)}\n")
        known.extend(new)
        if query in reason:
            return True, reason


def print_proof(fact, reason, indent=0):
    how = reason[fact]
    pad = "    " * indent
    if how == "given fact":
        print(f"{pad}{text(fact)}   [given]")
    else:
        rule_no, _, used = how
        print(f"{pad}{text(fact)}   [Rule {rule_no}]")
        for f in used:
            print_proof(f, reason, indent + 1)


def main():
    print(f"USN: {USN}")
    print("Rules:")
    for i, (rule_text, _, _) in enumerate(RULES, 1):
        print(f"  {i}. {rule_text}")
    print("Facts:")
    for f in FACTS:
        print(f"  - {text(f)}")
    print(f"Query: {text(QUERY)}\n")

    print("Forward chaining:")
    proved, reason = forward_chain(FACTS, RULES, QUERY)
    if proved:
        print(f"Query {text(QUERY)} is PROVED.\n")
        print("Proof tree (conclusion first, premises indented below):")
        print_proof(QUERY, reason)
    else:
        print(f"Query {text(QUERY)} cannot be proved.")


if __name__ == "__main__":
    main()
