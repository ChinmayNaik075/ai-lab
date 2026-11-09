# Week 7: Unification in First Order Logic
#
# Notation: variables start with a lowercase letter (x, y, z),
#           constants start with an uppercase letter (John, Apple),
#           compound terms / predicates are written Name(arg1, arg2, ...).
#
# UNIFY(x, y, theta):
#   if theta = failure            : return failure
#   if x == y                     : return theta
#   if x is a variable            : return UNIFY-VAR(x, y, theta)
#   if y is a variable            : return UNIFY-VAR(y, x, theta)
#   if x, y are compound          : names and argument counts must match,
#                                   then unify the arguments one by one
#   otherwise                     : return failure
# UNIFY-VAR(var, x, theta):
#   if var already bound to val   : return UNIFY(val, x, theta)
#   if x is a bound variable      : return UNIFY(var, value of x, theta)
#   if var occurs inside x        : return failure   (occurs check)
#   else                          : return theta + {var / x}

import re

USN = "1WN24CS075"


# ---------- parsing "Knows(John, x)" into ("Knows", "John", "x") ----------
def parse(text):
    tokens = re.findall(r"[A-Za-z_][A-Za-z0-9_]*|[(),]", text)
    pos = 0

    def term():
        nonlocal pos
        name = tokens[pos]
        pos += 1
        if pos < len(tokens) and tokens[pos] == "(":
            pos += 1
            args = [term()]
            while tokens[pos] == ",":
                pos += 1
                args.append(term())
            pos += 1                     # skip ")"
            return (name, *args)
        return name

    return term()


def is_variable(t):
    return isinstance(t, str) and t[0].islower()


def to_text(t):
    if isinstance(t, tuple):
        return f"{t[0]}({', '.join(to_text(a) for a in t[1:])})"
    return t


# ---------- unification ----------
def occurs(var, t, theta):
    if var == t:
        return True
    if is_variable(t) and t in theta:
        return occurs(var, theta[t], theta)
    if isinstance(t, tuple):
        return any(occurs(var, a, theta) for a in t[1:])
    return False


def unify(x, y, theta, trace):
    if theta is None:
        return None
    if x == y:
        return theta
    if is_variable(x):
        return unify_var(x, y, theta, trace)
    if is_variable(y):
        return unify_var(y, x, theta, trace)
    if isinstance(x, tuple) and isinstance(y, tuple):
        if x[0] != y[0] or len(x) != len(y):
            trace.append(f"fail: {to_text(x)} and {to_text(y)} have different "
                         f"{'symbols' if x[0] != y[0] else 'number of arguments'}")
            return None
        for a, b in zip(x[1:], y[1:]):
            theta = unify(a, b, theta, trace)
            if theta is None:
                return None
        return theta
    trace.append(f"fail: cannot unify {to_text(x)} with {to_text(y)}")
    return None


def unify_var(var, x, theta, trace):
    if var in theta:
        return unify(theta[var], x, theta, trace)
    if is_variable(x) and x in theta:
        return unify(var, theta[x], theta, trace)
    if occurs(var, x, theta):
        trace.append(f"fail: occurs check, {var} appears in {to_text(x)}")
        return None
    trace.append(f"substitute {var} / {to_text(x)}")
    return {**theta, var: x}


def substitute(t, theta):
    if is_variable(t) and t in theta:
        return substitute(theta[t], theta)
    if isinstance(t, tuple):
        return (t[0], *(substitute(a, theta) for a in t[1:]))
    return t


def main():
    print(f"USN: {USN}")
    examples = [
        ("Eats(x, Apple)", "Eats(Riya, y)"),
        ("Knows(John, x)", "Knows(y, Mother(y))"),
        ("P(x, h(y))", "P(A, f(z))"),
        ("Knows(John, x)", "Knows(x, Elisabeth)"),
        ("P(f(A), g(y))", "P(x, x)"),
        ("Q(x, F(x))", "Q(y, y)"),
        ("Likes(x, y, z)", "Likes(John, Ice)"),
    ]
    for i, (a, b) in enumerate(examples, 1):
        print(f"\n{i}. UNIFY( {a} , {b} )")
        trace = []
        theta = unify(parse(a), parse(b), {}, trace)
        for line in trace:
            print("     " + line)
        if theta is None:
            print("   Result: FAILURE")
        else:
            mgu = {v: to_text(substitute(v, theta)) for v in theta}
            print("   MGU   : {" + ", ".join(f"{v}/{t}" for v, t in mgu.items()) + "}")
            print("   Unified expression:", to_text(substitute(parse(a), theta)))


if __name__ == "__main__":
    main()
