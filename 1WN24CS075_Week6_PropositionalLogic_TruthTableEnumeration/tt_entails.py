# Week 6: Propositional logic - truth-table enumeration for entailment
#
# KB entails alpha (KB |= alpha) if alpha is true in EVERY model where KB is
# true. TT-ENTAILS enumerates all 2^n assignments of the n symbols:
#
#   TT-ENTAILS(KB, alpha):  symbols <- symbols in KB and alpha
#                           return TT-CHECK-ALL(KB, alpha, symbols, {})
#   TT-CHECK-ALL(KB, alpha, symbols, model):
#       if symbols is empty:
#           if PL-TRUE(KB, model): return PL-TRUE(alpha, model)
#           else: return true          # KB false here, nothing to check
#       P <- first(symbols)
#       return TT-CHECK-ALL(..., model + {P = true}) and
#              TT-CHECK-ALL(..., model + {P = false})
#
# Knowledge base (from the lab PPT):  Q -> P,   P -> not Q,   Q or R
# Queries: R,  R -> P,  Q -> R

from itertools import product

USN = "1WN24CS075"
SYMBOLS = ["P", "Q", "R"]


def implies(a, b):
    return (not a) or b


# Each sentence is (text, function of the model)
KB = [
    ("Q -> P", lambda m: implies(m["Q"], m["P"])),
    ("P -> ~Q", lambda m: implies(m["P"], not m["Q"])),
    ("Q v R", lambda m: m["Q"] or m["R"]),
]
QUERIES = [
    ("R", lambda m: m["R"]),
    ("R -> P", lambda m: implies(m["R"], m["P"])),
    ("Q -> R", lambda m: implies(m["Q"], m["R"])),
]


def pl_true_kb(model):
    return all(f(model) for _, f in KB)


def tt_check_all(alpha, symbols, model):
    if not symbols:
        if pl_true_kb(model):
            return alpha(model)
        return True
    p, rest = symbols[0], symbols[1:]
    return (tt_check_all(alpha, rest, {**model, p: True}) and
            tt_check_all(alpha, rest, {**model, p: False}))


def tt_entails(alpha):
    return tt_check_all(alpha, SYMBOLS, {})


def tf(value):
    return "T" if value else "F"


def main():
    print(f"USN: {USN}")
    print("Knowledge base: " + ",  ".join(text for text, _ in KB))
    print("\nTruth table:")
    headers = SYMBOLS + [t for t, _ in KB] + ["KB"] + [t for t, _ in QUERIES]
    widths = [max(len(h), 2) for h in headers]
    print(" | ".join(h.center(w) for h, w in zip(headers, widths)))
    print("-+-".join("-" * w for w in widths))
    kb_models = []
    for values in product([False, True], repeat=len(SYMBOLS)):
        m = dict(zip(SYMBOLS, values))
        kb = pl_true_kb(m)
        if kb:
            kb_models.append(m)
        row = [tf(v) for v in values] + [tf(f(m)) for _, f in KB] + [tf(kb)] + [tf(f(m)) for _, f in QUERIES]
        line = " | ".join(c.center(w) for c, w in zip(row, widths))
        print(line + ("   <- KB true" if kb else ""))

    print("\nModels in which KB is true:")
    for m in kb_models:
        print("   " + ", ".join(f"{s}={tf(v)}" for s, v in m.items()))

    print("\nEntailment results (TT-ENTAILS):")
    for text, f in QUERIES:
        result = tt_entails(f)
        print(f"   KB |= {text:7} ? {'YES' if result else 'NO'}")


if __name__ == "__main__":
    main()
