from fractions import Fraction

def NOT(x):
    return 1 - x

def AND(x, y):
    return x * y


def expr_to_str(expr):
    t = expr[0]
    if t == "const":
        return expr[1]
    if t == "not":
        return f"NOT({expr_to_str(expr[1])})"
    if t == "and":
        return f"AND({expr_to_str(expr[1])}, {expr_to_str(expr[2])})"
    raise ValueError("bad expr")


def eval_expr(expr, memo=None):
    if memo is None:
        memo = {}

    key = repr(expr)
    if key in memo:
        return memo[key]

    t = expr[0]

    if t == "const":
        if expr[1] == "P0_4":
            val = Fraction(2, 5)
        elif expr[1] == "P0_5":
            val = Fraction(1, 2)
        else:
            raise ValueError("unknown constant")
    elif t == "not":
        val = 1 - eval_expr(expr[1], memo)
    elif t == "and":
        val = eval_expr(expr[1], memo) * eval_expr(expr[2], memo)
    else:
        raise ValueError("bad expr")

    memo[key] = val
    return val


def search_exact_memo(target_str, max_gates=20, verbose=True):
    target = Fraction(target_str)

    best = {
        Fraction(2, 5): (0, ("const", "P0_4")),
        Fraction(1, 2): (0, ("const", "P0_5")),
    }

    layer = {
        0: {Fraction(2, 5), Fraction(1, 2)}
    }

    if target in best:
        return best[target]

    for g in range(1, max_gates + 1):
        current = {}

        # NOT expansions
        for v in layer[g - 1]:
            nv = NOT(v)
            if nv not in best and nv not in current:
                current[nv] = ("not", best[v][1])

        # AND expansions
        for g1 in range(g):
            g2 = g - 1 - g1
            if g1 not in layer or g2 not in layer:
                continue

            for a in layer[g1]:
                for b in layer[g2]:
                    nv = AND(a, b)

                    if nv in best or nv in current:
                        continue

                    ea = best[a][1]
                    eb = best[b][1]

                    if expr_to_str(ea) <= expr_to_str(eb):
                        expr = ("and", ea, eb)
                    else:
                        expr = ("and", eb, ea)

                    current[nv] = expr

        layer[g] = set(current.keys())

        for v, expr in current.items():
            best[v] = (g, expr)

        if verbose:
            print(f"gates={g}, new values={len(current)}")

        if target in current:
            return g, current[target]

    return None


def emit_code_memo(expr):
    lines = []
    memo = {}
    counter = [1]

    def build(node):
        key = repr(node)
        if key in memo:
            return memo[key]

        kind = node[0]

        if kind == "const":
            memo[key] = node[1]
            return node[1]

        if kind == "not":
            x = build(node[1])
            name = f"w{counter[0]}"
            counter[0] += 1
            lines.append(f"{name} = NOT({x})")
            memo[key] = name
            return name

        if kind == "and":
            x = build(node[1])
            y = build(node[2])
            name = f"w{counter[0]}"
            counter[0] += 1
            lines.append(f"{name} = AND({x}, {y})")
            memo[key] = name
            return name

        raise ValueError("bad node")

    out = build(expr)
    return lines, out


if __name__ == "__main__":
    targets = ["0.8881188", "0.5555555", "0.2119209"]

    for target in targets:
        print(f"\nSearching for target = {target}")
        result = search_exact_memo(target, max_gates=50, verbose=True)

        if result is None:
            print("No exact match found up to 50 gates.")
        else:
            gates, expr = result
            print(f"\nFound exact match for {target} with {gates} gates")
            print("Expression:")
            print(expr_to_str(expr))

            exact_val = eval_expr(expr)
            print("Exact value:", exact_val)
            print("Decimal    :", float(exact_val))

            print("\nCode:")
            print("P0_4 = 0.4")
            print("P0_5 = 0.5")
            code, out = emit_code_memo(expr)
            for line in code:
                print(line)
            print(f"ans = {out}")
            print("-" * 60)