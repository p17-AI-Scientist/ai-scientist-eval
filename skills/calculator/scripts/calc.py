#!/usr/bin/env python3
"""Exact and numeric calculator for exam work. Python standard library only.

Usage:
    python3 calc.py 'EXPR' ['EXPR' ...]
    python3 calc.py --exact 'EXPR'          # 1/3 and 0.1 stay exact fractions
    python3 calc.py 'p = 0.1; n = 20; binom_cdf(3, n, p)'
    python3 calc.py --list                  # show all names

Statements are separated by ';' or new lines. `name = EXPR` sets a variable.
The value of each expression statement is printed. Only arithmetic, function
calls, and the names in --list are allowed: no imports, no files.
"""

import argparse
import ast
import cmath
import ipaddress
import itertools
import math
import operator
import statistics
import sys
from fractions import Fraction

MAX_EXPONENT = 100_000  # stops calculations that never end, such as 10**10**10


# Probability distributions ---------------------------------------------------

def binom_pmf(k, n, p):
    """P[X = k] for X ~ Bin(n, p)."""
    return math.comb(n, k) * p**k * (1 - p) ** (n - k) if 0 <= k <= n else 0


def binom_cdf(k, n, p):
    """P[X <= k] for X ~ Bin(n, p)."""
    return sum(binom_pmf(i, n, p) for i in range(0, min(k, n) + 1))


def poisson_pmf(k, lam):
    """P[X = k] for X ~ Poisson(lam)."""
    return math.exp(-lam) * lam**k / math.factorial(k) if k >= 0 else 0


def poisson_cdf(k, lam):
    """P[X <= k] for X ~ Poisson(lam)."""
    return sum(poisson_pmf(i, lam) for i in range(0, k + 1))


def geom_pmf(k, p):
    """P[X = k] for X ~ Geom(p) on {1, 2, ...} (number of trials up to the first success)."""
    return (1 - p) ** (k - 1) * p if k >= 1 else 0


def geom_cdf(k, p):
    """P[X <= k] for X ~ Geom(p) on {1, 2, ...}."""
    return 1 - (1 - p) ** k if k >= 1 else 0


def hypergeom_pmf(k, N, K, n):
    """P[X = k]: k successes in n draws without replacement from N items, K of them successes."""
    return math.comb(K, k) * math.comb(N - K, n - k) / math.comb(N, n)


def expon_cdf(x, lam):
    """P[X <= x] for X ~ Exp(lam) (rate lam, mean 1/lam)."""
    return 1 - math.exp(-lam * x) if x >= 0 else 0


def uniform_cdf(x, a, b):
    """P[X <= x] for X ~ U(a, b)."""
    return min(1, max(0, (x - a) / (b - a)))


def normal_pdf(x, mu=0, sigma=1):
    return statistics.NormalDist(mu, sigma).pdf(x)


def normal_cdf(x, mu=0, sigma=1):
    return statistics.NormalDist(mu, sigma).cdf(x)


def normal_ppf(q, mu=0, sigma=1):
    """Quantile: the x with P[X <= x] = q."""
    return statistics.NormalDist(mu, sigma).inv_cdf(q)


# Combinatorics, number theory, and bits ---------------------------------------

def modinv(a, m):
    """The inverse of a modulo m."""
    return pow(a, -1, m)


def egcd(a, b):
    """(g, x, y) with a*x + b*y = g = gcd(a, b)."""
    if b == 0:
        return (a, 1, 0)
    g, x, y = egcd(b, a % b)
    return (g, y, x - (a // b) * y)


def crt(remainders, moduli):
    """The x with x = r_i (mod m_i) for pairwise coprime m_i, and the product of the m_i."""
    x, m = 0, 1
    for r, mi in zip(remainders, moduli):
        x += (r - x) * modinv(m, mi) % mi * m
        m *= mi
    return (x % m, m)


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d, s = d // 2, s + 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):  # exact for n < 3.3e24
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def factorize(n):
    """Prime factors of n, with repeats."""
    out, d = [], 2
    while d * d <= n:
        while n % d == 0:
            out.append(d)
            n //= d
        d += 1
    return out + ([n] if n > 1 else [])


def phi(n):
    """Euler's totient."""
    result = n
    for p in set(factorize(n)):
        result -= result // p
    return result


def stirling2(n, k):
    """Number of ways to split n items into k non-empty groups."""
    return sum((-1) ** i * math.comb(k, i) * (k - i) ** n for i in range(k + 1)) // math.factorial(k)


def popcount(n):
    return bin(n).count("1")


def bits(n, width=0):
    """n in binary, with leading zeros up to width."""
    return format(n, f"0{width}b")


def entropy(probs, base=2):
    """Shannon entropy of a distribution."""
    return -sum(p * math.log(p, base) for p in probs if p > 0)


NAMES = {
    # numbers and types
    "Fraction": Fraction, "F": Fraction, "int": int, "float": float, "complex": complex,
    "abs": abs, "round": round, "min": min, "max": max, "sum": sum, "len": len,
    "range": range, "map": lambda f, *its: list(map(f, *its)), "filter": lambda f, it: list(filter(f, it)),
    "zip": lambda *its: list(zip(*its)), "enumerate": lambda it, start=0: list(enumerate(it, start)),
    "reversed": lambda it: list(reversed(it)), "any": any, "all": all, "str": str, "list": list, "tuple": tuple, "set": set, "sorted": sorted,
    "pow": pow, "divmod": divmod, "bin": bin, "hex": hex, "oct": oct, "chr": chr, "ord": ord,
    "pi": math.pi, "e": math.e, "inf": math.inf, "tau": math.tau,
    # math
    **{n: getattr(math, n) for n in (
        "sqrt", "isqrt", "exp", "log", "log2", "log10", "log1p", "sin", "cos", "tan", "asin",
        "acos", "atan", "atan2", "sinh", "cosh", "tanh", "degrees", "radians", "floor", "ceil",
        "trunc", "factorial", "comb", "perm", "gcd", "lcm", "prod", "fsum", "hypot", "dist",
        "isclose", "gamma", "lgamma", "erf", "erfc", "cbrt",
    ) if hasattr(math, n)},
    "cmath": cmath,
    # statistics
    **{n: getattr(statistics, n) for n in (
        "mean", "fmean", "geometric_mean", "harmonic_mean", "median", "mode", "multimode",
        "pstdev", "pvariance", "stdev", "variance", "quantiles", "covariance", "correlation",
        "linear_regression", "NormalDist",
    ) if hasattr(statistics, n)},
    # combinatorics
    "permutations": lambda it, r=None: list(itertools.permutations(it, r)),
    "combinations": lambda it, r: list(itertools.combinations(it, r)),
    "product_of": lambda *its, repeat=1: list(itertools.product(*its, repeat=repeat)),
    "stirling2": stirling2,
    # distributions
    "binom_pmf": binom_pmf, "binom_cdf": binom_cdf, "poisson_pmf": poisson_pmf,
    "poisson_cdf": poisson_cdf, "geom_pmf": geom_pmf, "geom_cdf": geom_cdf,
    "hypergeom_pmf": hypergeom_pmf, "expon_cdf": expon_cdf, "uniform_cdf": uniform_cdf,
    "normal_pdf": normal_pdf, "normal_cdf": normal_cdf, "normal_ppf": normal_ppf,
    "entropy": entropy,
    # number theory and bits
    "modinv": modinv, "egcd": egcd, "crt": crt, "is_prime": is_prime, "factorize": factorize,
    "phi": phi, "popcount": popcount, "bits": bits,
    # networks
    "ip_network": lambda s, strict=False: ipaddress.ip_network(s, strict=strict),
    "ip_address": ipaddress.ip_address,
}

BIN_OPS = {
    ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
    ast.Div: operator.truediv, ast.FloorDiv: operator.floordiv, ast.Mod: operator.mod,
    ast.Pow: operator.pow, ast.BitAnd: operator.and_, ast.BitOr: operator.or_,
    ast.BitXor: operator.xor, ast.LShift: operator.lshift, ast.RShift: operator.rshift,
    ast.MatMult: None,
}
UNARY_OPS = {ast.UAdd: operator.pos, ast.USub: operator.neg, ast.Not: operator.not_, ast.Invert: operator.invert}
CMP_OPS = {
    ast.Eq: operator.eq, ast.NotEq: operator.ne, ast.Lt: operator.lt, ast.LtE: operator.le,
    ast.Gt: operator.gt, ast.GtE: operator.ge, ast.In: lambda a, b: a in b,
    ast.NotIn: lambda a, b: a not in b,
}


class CalcError(Exception):
    pass


class Evaluator:
    def __init__(self, exact: bool):
        self.exact = exact
        self.vars: dict = {}

    def run(self, source: str) -> list:
        """Run the statements. Return the value of each expression statement."""
        try:
            tree = ast.parse(source, mode="exec")
        except SyntaxError as exc:
            raise CalcError(f"syntax error: {exc.msg}") from None
        values = []
        for stmt in tree.body:
            if isinstance(stmt, ast.Expr):
                values.append(self.eval(stmt.value))
            elif isinstance(stmt, ast.Assign) and all(isinstance(t, ast.Name) for t in stmt.targets):
                value = self.eval(stmt.value)
                for target in stmt.targets:
                    self._check_name(target.id)
                    self.vars[target.id] = value
            else:
                raise CalcError(f"not allowed: {type(stmt).__name__} (use expressions and 'name = expr')")
        return values

    def eval(self, node):  # noqa: C901 - one branch for each node type
        if isinstance(node, ast.Constant):
            if isinstance(node.value, bool) or node.value is None or isinstance(node.value, str):
                return node.value
            if isinstance(node.value, float):
                return Fraction(str(node.value)) if self.exact else node.value
            if isinstance(node.value, int):
                return node.value
            if isinstance(node.value, complex):
                return node.value
            raise CalcError(f"constant not allowed: {node.value!r}")
        if isinstance(node, ast.Name):
            if node.id in self.vars:
                return self.vars[node.id]
            if node.id in NAMES:
                return NAMES[node.id]
            raise CalcError(f"unknown name: {node.id} (run --list to see the names)")
        if isinstance(node, ast.BinOp):
            op = BIN_OPS.get(type(node.op))
            if op is None:
                raise CalcError(f"operator not allowed: {type(node.op).__name__}")
            left, right = self.eval(node.left), self.eval(node.right)
            if self.exact and isinstance(node.op, ast.Div) and all(isinstance(v, (int, Fraction)) for v in (left, right)):
                return Fraction(left) / right
            if isinstance(node.op, ast.Pow) and isinstance(right, (int, Fraction)) and abs(right) > MAX_EXPONENT:
                raise CalcError(f"exponent larger than {MAX_EXPONENT}")
            if isinstance(node.op, ast.LShift) and isinstance(right, int) and right > MAX_EXPONENT:
                raise CalcError(f"shift larger than {MAX_EXPONENT}")
            return op(left, right)
        if isinstance(node, ast.UnaryOp):
            return UNARY_OPS[type(node.op)](self.eval(node.operand))
        if isinstance(node, ast.BoolOp):
            values = [self.eval(v) for v in node.values]
            return all(values) if isinstance(node.op, ast.And) else any(values)
        if isinstance(node, ast.Compare):
            left = self.eval(node.left)
            for op, comparator in zip(node.ops, node.comparators):
                right = self.eval(comparator)
                if not CMP_OPS[type(op)](left, right):
                    return False
                left = right
            return True
        if isinstance(node, ast.IfExp):
            return self.eval(node.body) if self.eval(node.test) else self.eval(node.orelse)
        if isinstance(node, ast.Call):
            func = self.eval(node.func)
            args = []
            for arg in node.args:
                if isinstance(arg, ast.Starred):
                    args.extend(self.eval(arg.value))
                else:
                    args.append(self.eval(arg))
            kwargs = {kw.arg: self.eval(kw.value) for kw in node.keywords if kw.arg}
            return func(*args, **kwargs)
        if isinstance(node, ast.Attribute):
            self._check_name(node.attr)
            return getattr(self.eval(node.value), node.attr)
        if isinstance(node, ast.Subscript):
            return self.eval(node.value)[self.eval(node.slice)]
        if isinstance(node, ast.Slice):
            return slice(*(self.eval(p) if p is not None else None for p in (node.lower, node.upper, node.step)))
        if isinstance(node, (ast.Tuple, ast.List, ast.Set)):
            items = [self.eval(e) for e in node.elts]
            return {ast.Tuple: tuple, ast.List: list, ast.Set: set}[type(node)](items)
        if isinstance(node, ast.Dict):
            return {self.eval(k): self.eval(v) for k, v in zip(node.keys, node.values)}
        if isinstance(node, (ast.ListComp, ast.GeneratorExp, ast.SetComp)):
            items = self._comprehension(node.elt, node.generators)
            return set(items) if isinstance(node, ast.SetComp) else items
        if isinstance(node, ast.Lambda):
            return self._lambda(node)
        raise CalcError(f"not allowed: {type(node).__name__}")

    def _comprehension(self, elt, generators, index=0):
        if index == len(generators):
            return [self.eval(elt)]
        gen = generators[index]
        if not isinstance(gen.target, ast.Name):
            raise CalcError("comprehension target must be one name")
        out, saved = [], self.vars.get(gen.target.id, _MISSING)
        try:
            for item in self.eval(gen.iter):
                self.vars[gen.target.id] = item
                if all(self.eval(cond) for cond in gen.ifs):
                    out.extend(self._comprehension(elt, generators, index + 1))
        finally:
            self._restore(gen.target.id, saved)
        return out

    def _lambda(self, node):
        params = [a.arg for a in node.args.args]

        def fn(*args):
            if len(args) != len(params):
                raise CalcError(f"lambda takes {len(params)} arguments")
            saved = {p: self.vars.get(p, _MISSING) for p in params}
            self.vars.update(zip(params, args))
            try:
                return self.eval(node.body)
            finally:
                for p, v in saved.items():
                    self._restore(p, v)

        return fn

    def _restore(self, name, value):
        if value is _MISSING:
            self.vars.pop(name, None)
        else:
            self.vars[name] = value

    @staticmethod
    def _check_name(name: str):
        if name.startswith("_"):
            raise CalcError(f"names that start with '_' are not allowed: {name}")


_MISSING = object()


def show(value) -> str:
    """The value, and a decimal form for fractions and long floats."""
    if isinstance(value, bool):
        return str(value)
    if isinstance(value, Fraction):
        if value.denominator == 1:
            return str(value.numerator)
        return f"{value}  (= {float(value):.12g})"
    if isinstance(value, float):
        frac = Fraction(value).limit_denominator(1000)
        hint = f"  (~ {frac})" if frac.denominator > 1 and math.isclose(float(frac), value, rel_tol=1e-12) else ""
        return f"{value:.12g}{hint}"
    return repr(value) if isinstance(value, str) else str(value)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("expr", nargs="*", help="statements to run; several arguments share their variables")
    parser.add_argument("--exact", action="store_true", help="division of integers and decimal literals give exact fractions")
    parser.add_argument("--list", action="store_true", help="show all names and stop")
    args = parser.parse_args(argv)
    if args.list:
        print(" ".join(sorted(NAMES)))
        return 0
    if not args.expr:
        parser.print_usage()
        return 2
    evaluator = Evaluator(exact=args.exact)
    status = 0
    for source in args.expr:
        try:
            for value in evaluator.run(source):
                print(show(value))
        except CalcError as exc:
            print(f"error: {exc}", file=sys.stderr)
            status = 1
        except (ArithmeticError, ValueError, TypeError, IndexError, KeyError) as exc:
            print(f"error: {type(exc).__name__}: {exc}", file=sys.stderr)
            status = 1
    return status


if __name__ == "__main__":
    sys.exit(main())
