# Answer B.3: Defeating a naïve "' OR '" substring filter (1 point)

**The server’s defence can be bypassed because it only looks for the exact literal substring `" OR "` (space‑OR‑space) and it is both case‑sensitive and does not consider alternative ways of expressing the same logical condition.**

### Reasoning
1. **What the filter does**
   - It scans the raw user input for the three‑character pattern `" OR "` (a space, the letters `OR`, and another space).
   - If the pattern is found, the request is rejected; otherwise it is accepted.
   - The filter does **not** perform any of the following:
     * case‑folding (so `or` or `Or` are ignored),
     * normalising whitespace (tabs, newlines, multiple spaces),
     * handling SQL comments, or
     * URL‑decoding before the check.

2. **SQL syntax that yields the same effect without the exact pattern**
   - The goal of the classic payload `' OR '1' = '1` is to close the original string literal, inject a logical *OR* that is always true, and thereby make the `WHERE` clause true for every row.
   - The *OR* operator can be expressed in many ways that do not contain the exact substring `" OR "`:
     * **Different case** – `" or "` or `" Or "` – will not match a case‑sensitive check.
     * **No trailing space** – e.g. `"' OR'1'='1"`.  The pattern `" OR "` requires a space *after* `OR`; by placing the next character directly after `OR` the filter is evaded.
     * **SQL comment to hide the space** – `"' OR/**/1=1"` or `"' OR--
   1=1"`.  The comment consumes the space that would otherwise appear after `OR`, so the literal `" OR "` never occurs.
     * **Alternative logical operator** – many DBMSes accept `||` (logical OR) or the keyword `UNION` to achieve a similar effect, e.g. `"' || '1'='1"`.
     * **Whitespace tricks** – use a tab (`\t`) or newline (`\n`) instead of a space: `"' OR\t'1'='1"`.  The filter that looks for a literal space character will miss these.
     * **URL‑encoding** – if the input is URL‑decoded *after* the filter, an attacker can send `%20OR%20`; the raw request contains `%20OR%20` (no literal spaces), passes the check, and later becomes `" OR "` when the server decodes it.

3. **Concrete bypass example**
   ```
   user_input = "' OR/**/1=1--"
   # After concatenation in the naïve code:
   # SELECT * FROM users WHERE username='' OR/**/1=1--'
   # The comment `/**/` removes the space after OR, so the exact pattern " OR " never appears.
   ```
   The resulting query is syntactically valid, the `OR` condition is still evaluated, and the comment ensures the rest of the statement is ignored. The filter sees no `" OR "` and therefore accepts the payload.

4. **Why the bypass works**
   - The filter’s rule is *syntactic* and limited to a single literal; it does not understand the semantics of SQL.
   - By altering the representation of the logical operator (case, whitespace, comments, alternative operators), the attacker preserves the malicious logic while avoiding the exact substring the filter checks.

### Conclusion
A defence that merely searches for the literal substring `" OR "` is insufficient. An attacker can bypass it by:
* changing the case of `OR`,
* removing the trailing space (e.g., `"' OR'1=1"`),
* inserting SQL comments or other whitespace characters, or
* relying on URL‑encoding that is decoded after the filter.
To be effective, input validation must use *parameterised queries* or robust escaping rather than naive substring matching.
