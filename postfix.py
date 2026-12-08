#!/usr/bin/env python3

ops = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": lambda a, b: a // b,
}

def eval_expr(s):
    items = s.split()
    i = 0

    while i < len(items):
        token = items[i]
        if token in ops:
            a = int(items[i - 2])
            b = int(items[i - 1])
            res = ops[token](a, b)

            items[i - 2] = str(res)

            del items[i]
            del items[i - 1]

            i -= 1
        else:
            i += 1

    return items[0]
