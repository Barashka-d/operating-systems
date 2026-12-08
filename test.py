#!/usr/bin/env python3
import postfix

tests = [
    ("1 2 +"),
    ("1 2 -"),
    ("2 1 -"),
    ("2 2 + 3 *"),
    ("2 2 * 3 +"),
    ("2 2 3 * +"),
    ("10 2 /"),
    ("5 2 * 2 /"),
    ("5 2 /"),
    ("5 2 / 2 *"),
]

for expr in tests:
    result = postfix.eval_expr(expr)
    print(f"{expr!r:14} -> {result}")