## Question B.4 (1 point)

To defeat the server's defense that checks for the equals sign (`=`) in the input, an attacker can use various techniques to bypass this check. Here are a few methods:

1. **Using comparison operators**: Instead of using the equals sign, an attacker can use other comparison operators that achieve the same result. For example, `' OR '1' LIKE '1` uses the `LIKE` operator, which is often used for pattern matching in SQL.

2. **Using comments**: SQL allows the use of comments to ignore parts of a query. An attacker can use comments to bypass the check. For example, `' OR '1' = '1'--` (the `--` starts a comment, so the server might not catch the `=` sign).

3. **Using case variation**: The server might be case-sensitive or case-insensitive when checking for the equals sign. An attacker can try using different cases to bypass the check. For example, `' OR '1' = '1'` (using uppercase `=`).

4. **Using concatenation**: SQL allows string concatenation using operators like `||` or `+`. An attacker can use concatenation to bypass the check. For example, `' OR '1' || '' = '1'` (this concatenates an empty string with `1`, making it harder to detect the `=` sign).

5. **Using hexadecimal or Unicode encoding**: An attacker can encode the equals sign in hexadecimal or Unicode to bypass the check. For example, `' OR '1' %3D '1` (this is the hexadecimal encoding of `=`).