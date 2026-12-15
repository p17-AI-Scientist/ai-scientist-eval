# Question B.3 (1 point)

**Suppose the web service rejects any input that contains the exact substring `' OR '` (the word OR surrounded by single spaces). How can an attacker defeat this defence?**

---

## Answer

The filter is *string‑based* and looks for the literal sequence `' OR '` (single‑quote, space, `OR`, space, single‑quote).  An attacker can evade it by altering the way the logical `OR` operator appears in the SQL statement while preserving its semantics.  Common techniques are:

1. **Remove the spaces** – `"'OR'1'='1"` (or `'OR'1'='1`) does not contain the substring `' OR '` because there is no space before or after `OR`.  In SQL the operator does not require surrounding spaces, so the query still evaluates to true.

2. **Use SQL comments to split the pattern** – The attacker can inject a comment between the spaces, for example:
   ```
   ' /* */OR /* */ '1' = '1
   ```
   The resulting text contains the characters `OR` but never the exact `' OR '` sequence; the comment `/* */` is ignored by the SQL parser, leaving the logic unchanged.

3. **Obfuscate with alternative operators** – Many SQL dialects accept `||` as a logical OR, or allow the word `OR` in mixed case (`Or`, `oR`, `or`).  A filter that is case‑sensitive will miss these variants:
   ```
   ' oR '1'='1   -- or   ' OR'1'='1   (no trailing space)   or   ' OR--comment\n1'='1
   ```
   The database treats `OR` case‑insensitively, so the payload works.

4. **URL‑ or Unicode‑encoding** – The request can encode the spaces as `%20` or `+`.  If the filter operates on the raw request string *before* decoding, it will not see the literal spaces and therefore will not match `' OR '`.  After decoding the DB receives the proper `OR` operator.

5. **Use alternative boolean expressions** – The attacker can replace the `OR` with an equivalent always‑true predicate that does not contain the word `OR`, e.g.:
   ```sql
   ' UNION SELECT 1 --
   ```
   or
   ```sql
   ' || '1'='1   -- using the string‑concatenation operator which evaluates to true in some dialects.
   ```
   These avoid the forbidden substring altogether.

6. **Whitespace variations with non‑printable characters** – In many SQL parsers, any whitespace character (tab `\t`, newline `\n`, carriage‑return `\r`) separates tokens.  By inserting a tab or newline instead of a space, the pattern `' OR '` is not present:
   ```
   '\tOR\n'1'='1
   ```
   The DB still sees the `OR` operator.

---

## Why the defence fails

* The filter performs a *literal substring* match, not a syntactic analysis of the query.
* SQL syntax is flexible: spaces are optional, comments are ignored, case is irrelevant, and alternative operators exist.
* An attacker can therefore construct a semantically equivalent payload that never contains the exact rejected pattern, bypassing the check while still achieving the same logical effect (an always‑true condition or a UNION‑based injection).

---

## Conclusion

By modifying the payload—removing or replacing spaces, inserting comments, using different case, employing URL/Unicode encoding, or using alternative boolean expressions—an attacker can circumvent a naïve `' OR '` substring filter and successfully execute an SQL injection.
