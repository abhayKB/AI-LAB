def is_variable(x):
    return isinstance(x, str) and x[0].islower()


def apply_substitution(term, subs):
    while isinstance(term, str) and term in subs:
        term = subs[term]

    if isinstance(term, tuple):
        return tuple(apply_substitution(x, subs) for x in term)

    return term


def occurs(var, term, subs):
    term = apply_substitution(term, subs)

    if var == term:
        return True

    if isinstance(term, tuple):
        return any(occurs(var, x, subs) for x in term)

    return False


def unify(x, y, subs=None):

    if subs is None:
        subs = {}

    x = apply_substitution(x, subs)
    y = apply_substitution(y, subs)

    if x == y:
        return subs

    if is_variable(x):
        if occurs(x, y, subs):
            return None
        subs[x] = y
        return subs

    if is_variable(y):
        if occurs(y, x, subs):
            return None
        subs[y] = x
        return subs

    if isinstance(x, tuple) and isinstance(y, tuple):

        if len(x) != len(y) or x[0] != y[0]:
            return None

        for a, b in zip(x[1:], y[1:]):
            subs = unify(a, b, subs)

            if subs is None:
                return None
    print("Unification Failed")