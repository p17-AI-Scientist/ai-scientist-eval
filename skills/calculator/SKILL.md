---
name: calculator
description: Exact and numeric calculator (Python standard library) for arithmetic, fractions, combinatorics, probability distributions, statistics, number theory, bits, and IP networks. Use it for every calculation in an exam answer instead of mental arithmetic.
---

# Calculator

Run `scripts/calc.py` with `python3`. The script is in the `scripts/` folder of this skill. If the relative path does not work, find it with `find / -name calc.py -path '*calculator*' 2>/dev/null`.

```
python3 scripts/calc.py 'EXPR' ['EXPR' ...]
python3 scripts/calc.py --exact 'EXPR'     # 1/3 and 0.1 stay exact fractions
python3 scripts/calc.py --list             # all names
```

- Separate statements with `;`. Use `name = EXPR` for a variable. The script prints the value of each expression.
- Several arguments share their variables.
- Put the expression in single quotes.

## Examples

| Task | Command |
|---|---|
| Exact fractions | `calc.py --exact '1/3 + 1/6'` gives `1/2` |
| Binomial | `calc.py 'binom_pmf(2, 10, 0.3); binom_cdf(2, 10, 0.3)'` |
| Normal | `calc.py 'normal_cdf(1.96); normal_ppf(0.975); NormalDist(100, 15).cdf(130)'` |
| Statistics | `calc.py 'x = [2, 4, 4, 5]; mean(x); stdev(x); pvariance(x)'` |
| Counting | `calc.py 'comb(52, 5); perm(10, 3); factorial(6); stirling2(5, 2)'` |
| Sum over cases | `calc.py 'sum(comb(10, k) * 0.5**10 for k in range(3, 8))'` |
| Modular arithmetic | `calc.py 'pow(65, 17, 3233); modinv(17, 3120); egcd(240, 46); crt([2, 3], [3, 5])'` |
| Primes | `calc.py 'is_prime(2**61 - 1); factorize(3233); phi(3233)'` |
| Bits | `calc.py 'bits(0xF0 ^ 0x3C, 8); popcount(0b1011); hex(255); int("1011", 2)'` |
| IP networks | `calc.py "n = ip_network('192.168.10.77/27'); n; n.netmask; n.broadcast_address; n.num_addresses"` |
| Information | `calc.py 'entropy([0.5, 0.25, 0.25]); log2(26)'` |

Distributions: `binom_pmf/cdf(k, n, p)`, `poisson_pmf/cdf(k, lam)`, `geom_pmf/cdf(k, p)` (support 1, 2, ...), `hypergeom_pmf(k, N, K, n)`, `expon_cdf(x, lam)`, `uniform_cdf(x, a, b)`, `normal_pdf/cdf(x, mu, sigma)`, `normal_ppf(q, mu, sigma)`.

## Rules

- Check that the formula is correct before you trust the number. The calculator does not check the method.
- For a longer calculation (loops, a simulation, a matrix), write a short `python3` script instead.
- Write the formula and the result into the answer, not only the number.
