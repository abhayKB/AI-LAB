import math


def alpha_beta(node, depth, alpha, beta, maximizing):

    if not isinstance(node, list):
        return node

    if maximizing:
        value = -math.inf

        for child in node:

            value = max(
                value,
                alpha_beta(child, depth + 1,
                           alpha, beta, False)
            )

            alpha = max(alpha, value)

            if alpha >= beta:
                print("Pruned:", node[node.index(child)+1:])
                break

        return value

    else:
        value = math.inf

        for child in node:

            value = min(
                value,
                alpha_beta(child, depth + 1,
                           alpha, beta, True)
            )

            beta = min(beta, value)

            if alpha >= beta:
                print("Pruned:", node[node.index(child)+1:])
                break

        return value


tree = [
    [
        [10, 9],
        [14, 18]
    ],
    [
        [5, 4],
        [50, 3]
    ]
]
