# Question B.3: Defeating a Naive `' OR '` Filter

## The Defence

The web service rejects any input containing the literal substring `' OR '` (including spaces on both sides). This is a naive, signature-based detection approach that attempts to block a specific SQL injection pattern.

## How the Defence Can Be Defeated

There are several ways to bypass this filter while still achieving the same malicious effect:

### 1. Alternative Whitespace Characters

SQL ignores most whitespace characters between tokens. The attacker can replace the space character with any of the following, none of which will match the literal string `' OR '`:

- **Tab (`\t`)**: `'OR\t1'='1`
- **Newline (`\n`)**: `'OR\n1'='1`
- **Carriage return (`\r`)**: `'OR\r1'='1`
- **Multiple or varied whitespace**: `'O R  1'='1`

Example:

```sql
' OR '1'='1
```
becomes
```sql
' OR	'1'='1   -- tab between OR and the closing quote
```
or
```sql
' OR
'1'='1   -- newline between OR and the closing quote
```

These are semantically identical SQL to the database but do not contain the substring `' OR '`.

### 2. SQL Comments to Insert or Obscure Whitespace

SQL allows inline comments using `--` or `/* ... */`. The attacker can use these to separate tokens without literal spaces:

```sql
'/**/OR/**/'1'='1
```

Here, `/**/` is a comment that the SQL engine ignores but which breaks up the `' OR '` pattern so it never appears literally.

### 3. Case Variation

If the filter is not case-insensitive, the attacker can simply use uppercase or mixed case:

```sql
' or '1' = '1   -- lowercase
' Or '1' = '1   -- mixed case
```

Even if the filter is case-insensitive, combining case variation with whitespace tricks still defeats the filter.

### 4. Alternative Logical Equivalents

Instead of using `OR` at all, the attacker can use other SQL constructs that produce the same bypass effect:

- **`OR` replaced by equivalent expressions**:
  ```sql
  ' OR 1=1 --
  ```
  becomes
  ```sql
  ' OR 1=1   -- no quotes around 1 on either side, so no "' OR '" substring
  ```

- **`UNION`-based injection**:
  ```sql
  ' UNION SELECT username, password FROM users --
  ```

- **`AND` with tautologies or other tricks**:
  ```sql
  ' AND 1=1 --
  ```
  (If the query checks `WHERE username='...' AND password='...'`, this can cause the password check to be bypassed if it's `AND 1=1` always true.)

### 5. Double URL-Encoding or Other Encoding Tricks

If the filter is applied before URL decoding, the attacker can double-encode the space character. For example, a space encoded as `%20` can be further encoded as `%2520` (encoding the `%` as `%25`). After the first decode by the web server, it becomes `%20`, which is then decoded by the application into a space — but the filter never sees a literal space.

## Conclusion

Relying on a blacklist of specific substrings is a fundamentally flawed defence against SQL injection. The input space is effectively unbounded — whitespace, case, encoding, and alternative SQL syntax all provide inexhaustible ways to bypass such a filter. The only robust defence is to **separate data from code** using parameterized queries (prepared statements), which makes it impossible for user input to ever alter the SQL structure, regardless of its content.
