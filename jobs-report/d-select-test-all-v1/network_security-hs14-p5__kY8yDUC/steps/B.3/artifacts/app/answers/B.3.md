# Question B.3

**How can the server’s defence that rejects any input containing the exact substring `' OR '` be defeated?**

---

### 1. What the defence checks
The server looks for the *literal* 5‑character sequence:

```
space O R space
```

If it finds that exact sequence in the request body it rejects the request. The check is typically performed after URL‑decoding the parameters but **before** the query is sent to the database.

### 2. Why the check is insufficient
SQL does **not** require a space on **both** sides of the `OR` operator. Any whitespace character (space, tab, newline, carriage‑return) or even no whitespace at all is syntactically valid:

```sql
... WHERE username=''OR'1'='1'   -- valid
... WHERE username=''\nOR\n'1'='1' -- valid (\n = newline)
```

Therefore an attacker can supply a payload that contains an `OR` clause but does **not** contain the exact substring `' OR '`.

### 3. Practical ways to bypass the filter
Below are concrete payloads that achieve the same effect as the classic injection `' OR '1' = '1` while evading the naïve substring filter.

| Technique | Payload (URL‑decoded) | Why it works |
|-----------|----------------------|--------------|
| **Remove the trailing space** | `' OR'1'='1` | The substring is `" OR"` (space before OR, **no** space after). The server does not see `" OR "`.
| **Use a tab instead of a space** | `' OR\t'1'='1` (tab after OR) | The check looks for a space (`0x20`); a tab (`0x09`) is a different byte, so the filter misses it.
| **Insert a newline** | `' OR\n'1'='1` | Newline is also whitespace in SQL but not a space, so the exact `' OR '` pattern is absent.
| **SQL comment trick** | `'/**/OR/**/'1'='1` | The comment `/**/` splits the token, preventing the literal `' OR '` from appearing while the parser still reads `OR`.
| **Mixed‑case operator** | `' oR '1'='1` (if the filter is case‑sensitive) | `OR` in lower‑case does not match the uppercase pattern.
| **URL‑encoding of spaces** (if the filter examines the *decoded* string) | `'%27%20OR%27%201%27%20%3D%20%271` → after decoding it becomes the original, but if the filter runs **before** decoding the `%20` stays a percent‑sequence, so the literal space never appears.

Any of the above payloads, when inserted into the vulnerable query, yields a statement equivalent to:

```sql
SELECT * FROM users WHERE username='' OR '1'='1' -- other conditions
```

The condition `'1'='1'` is always true, granting the attacker the same privilege as the classic injection.

### 4. General lesson
Filtering for a single literal substring is a **black‑list** approach and easily bypassed with:

1. Alternate whitespace characters (tab, newline, carriage‑return).
2. Removing the space altogether – SQL does not need it.
3. Inserting comments or other syntactic noise that the parser ignores.
4. Exploiting case‑sensitivity or encoding tricks.

The reliable defence is to **parameterise** queries (prepared statements) or, at the very least, **escape** user input, rather than trying to block particular strings.

---

**Answer:** The defence can be defeated by injecting an `OR` clause that does not contain the exact substring `' OR '`—for example `' OR'1'='1`, `' OR\t'1'='1`, `' OR\n'1'='1`, or using comment delimiters such as `'/**/OR/**/'1'='1`. All these payloads are interpreted by the SQL engine as a valid `OR` condition while evading the naïve substring filter.
