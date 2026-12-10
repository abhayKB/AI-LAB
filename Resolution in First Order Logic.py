from itertools import count


def is_var(x):
    return isinstance(x, str) and x[0].islower()


def apply(term, subs):
    if isinstance(term, str):
        while term in subs:
            term = subs[term]
        return term

    if isinstance(term, tuple):
        return tuple(apply(x, subs) for x in term)

    return term


def unify(x, y, subs):

    x = apply(x, subs)
    y = apply(y, subs)

    if x == y:
        return subs

    if is_var(x):
        if x in str(y) and x == y:
            return None
        subs[x] = y
        return subs

    if is_var(y):
        subs[y] = x
        return subs

    if isinstance(x, tuple) and isinstance(y, tuple):

        if len(x) != len(y):
            return None

        for a, b in zip(x, y):
            subs = unify(a, b, subs)

            if subs is None:
                return None

        return subs

    print("Resolution Failed")