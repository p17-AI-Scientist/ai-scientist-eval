

The check can be defeated by utilizing alternative SQL operators that evaluate to a boolean `TRUE` condition without containing the literal equals sign (`=`).

### 1. Using the `LIKE` Operator
The most direct and common bypass is replacing the equality operator with the `LIKE` operator, which performs pattern matching in SQL:
```sql
' OR '1' LIKE '1'--
```
Here, `'1' LIKE '1'` evaluates to `TRUE`, achieving the exact same logical outcome as `'1' = '1'` while completely omitting the `=` character. A naive substring or regex filter looking only for `=` will not detect this payload.

### 2. Using `BETWEEN` or Other Comparison Operators
Other SQL boolean evaluators function identically in a `WHERE` clause and can be used to bypass the filter:
- **`BETWEEN`**: `' OR 1 BETWEEN 0 AND 1--` (Evaluates to `TRUE`)
- **Inequality/Comparison (`>`, `<`, `!=`, `<>`)**: `' OR 1 > 0--` or `' OR '1' != '0'--`

### Reasoning
SQL parsers treat `LIKE`, `BETWEEN`, and standard comparison operators as valid boolean evaluators, just like `=`. Because the web service's defense relies on a simple literal string match for `=` rather than proper parameterized queries or a comprehensive SQL syntax parser, it cannot distinguish between legitimate equality checks and malicious injection attempts that use syntactically equivalent but character-wise different operators. Consequently, the injected condition passes the filter, evaluates to `TRUE` at runtime, and allows the SQL injection to succeed.