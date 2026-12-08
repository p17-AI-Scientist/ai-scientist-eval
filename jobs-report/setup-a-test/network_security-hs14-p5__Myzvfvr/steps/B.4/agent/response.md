

The defense can be defeated by exploiting SQL's rich set of alternative comparison, pattern-matching, and logical constructs that evaluate to `TRUE` (or semantically equivalent tautologies) without containing the `=` character.

**1. Alternative Comparison Operators**
SQL supports `>`, `<`, `>=`, and `<=`. An attacker can replace string equality checks with numeric or lexicographical comparisons that always evaluate to true:
- `' OR '1' > '0'`
- `OR 100 > 10`
- `OR 'a' >= 'a'`
These bypass the `=` filter while preserving the malicious boolean logic.

**2. Pattern Matching and Membership Operators**
SQL provides `LIKE`, `IN`, `BETWEEN`, and regular expression operators (`REGEXP`/`RLIKE`). These can replicate equality or membership checks without using `=`:
- `' OR 'a' LIKE 'a'`
- `' OR '1' IN ('1')`
- `' OR 'alice' RLIKE '^alice$'`
The database parser treats these as valid boolean expressions that evaluate to `TRUE`, identical to `=` in the original attack.

**3. Null and Type-Check Tautologies**
The `IS NULL` and `IS NOT NULL` operators can be used to construct universal truth conditions:
- `' OR 1 IS NOT NULL`
- `' OR 'x' IS NOT NULL`
- `' OR CAST('1' AS INT) > 0`
These bypass the filter entirely while guaranteeing the `WHERE` clause is always satisfied.

**Rigorous Reasoning**
The server's defense implements a **lexical blacklist** targeting a single syntactic token. However, SQL is a declarative language where logical equivalence is expressed through multiple independent syntactic forms. The filter fails to perform semantic analysis, syntax tree parsing, or query plan validation. Because the database engine evaluates `LIKE`, `IN`, `IS NOT NULL`, and numeric comparisons as valid boolean predicates, the attacker can freely substitute the forbidden `=` with any syntactically distinct but semantically equivalent construct. This demonstrates that character-level filtering is fundamentally unsound against SQL injection: the search space of valid SQL syntax is combinatorially large, and no static substring blacklist can cover all logical alternatives. The only cryptographically and formally correct mitigation is parameterized queries (prepared statements), which separate SQL structure from user input at the protocol level, making syntactic substitution impossible.