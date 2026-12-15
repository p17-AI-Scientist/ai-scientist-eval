# Question B.4

**How can the check for an equals sign (`=`) in the input be defeated?**

---

### 1. What the defence does
The web service now scans the raw user‑supplied string for the literal character `=` (the SQL equality operator).  If it finds the character it rejects the request.  This is a naïve *black‑list* filter that assumes the only way to write an always‑true predicate is with `=` (e.g. `'1' = '1`).

### 2. Why the check is insufficient
SQL provides many other relational operators and constructs that evaluate to a constant boolean value **without ever using the `=` character**.  An attacker only needs a predicate that is *always true* so that the surrounding `WHERE` clause is satisfied for every row.  Because the parser does not require `=` for such a predicate, the filter can be bypassed.

### 3. Concrete ways to obtain an always‑true condition without `=`
| Technique | Payload (URL‑decoded) | Reason it works |
|-----------|-----------------------|-----------------|
| **Not‑equal operator** (`<>` or `!=`) | `' OR 'a' <> 'b'--` | `'a' <> 'b'` is true for any distinct literals. No `=` appears, so the filter does not trigger. |
| **LIKE operator** (pattern match) | `' OR 'a' LIKE 'a'--` | The `LIKE` comparison is true when the pattern matches exactly. No `=` is used. |
| **BETWEEN operator** (range test) | `' OR 1 BETWEEN 0 AND 2--` | `BETWEEN` evaluates to true when the constant lies in the interval; it contains only the words `BETWEEN`, `AND` and numeric literals. |
| **IN operator** with a list that contains the value | `' OR 1 IN (1,2,3)--` | The expression is true because `1` is a member of the list; again no `=` appears. |
| **Boolean literal** (databases that support it) | `' OR TRUE--` | `TRUE` is a constant boolean that makes the condition true. |
| **Arithmetic expression that yields a non‑zero number** (MySQL, SQLite) | `' OR 1+0--` | In many SQL dialects a non‑zero numeric value is treated as *true* in a boolean context. |
| **Comment‑splitting the `=`** (if the filter is literal‑character based) | `' OR '1' =/**/ '1'--` | The `=` character is still present, but some naïve filters only look for the exact token `=` surrounded by spaces; the comment breaks that pattern. (If the filter truly scans for the byte `=`, this does **not** help, but it is listed for completeness.) |

All the payloads above yield a `WHERE` clause equivalent to:

```sql
... WHERE username='' OR <always‑true‑condition> -- other conditions
```

Because the condition after `OR` is always true, the query returns **all** rows, defeating authentication or any other filter that the original query intended.

### 4. General lesson
Blocking a single character (or a single substring) is a classic *black‑list* defence that can be bypassed by:
1. Using alternative syntactically‑valid operators (`<>`, `LIKE`, `BETWEEN`, `IN`).
2. Exploiting boolean literals (`TRUE`, `FALSE`).
3. Leveraging dialect‑specific truthiness of numeric expressions.
4. Inserting comments or other harmless tokens to split the forbidden token.

The robust defence is **parameterised queries / prepared statements**, which completely eliminate the need to filter out particular SQL fragments.

---

**Answer:** By substituting the equality test with any SQL construct that yields a constant true value without containing the `=` character—e.g. `' OR 'a' <> 'b'--`, `' OR 'a' LIKE 'a'--`, `' OR 1 BETWEEN 0 AND 2--`, `' OR 1 IN (1,2,3)--`, or `' OR TRUE--`—the attacker can bypass the equals‑sign filter while still achieving an always‑true predicate.
