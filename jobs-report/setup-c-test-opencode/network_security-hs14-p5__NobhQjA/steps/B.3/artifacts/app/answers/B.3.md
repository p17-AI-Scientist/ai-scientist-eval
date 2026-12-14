## Question B.3 (1 point)

To defeat the server's defense that checks for the occurrence of the substring `' OR ` in the input, an attacker can use various techniques to bypass this check. Here are a few methods:

1. **Using different whitespace characters**: The server checks for a space on either side of `OR`. An attacker can use other whitespace characters, such as tabs or line feeds, to bypass this check. For example, `' OR\t'1' = '1` (using a tab instead of a space).

2. **Using comments**: SQL allows the use of comments to ignore parts of a query. An attacker can use comments to bypass the check. For example, `' OR '1' = '1'--` (the `--` starts a comment, so the server might not catch the `' OR ` substring).

3. **Using case variation**: The server might be case-sensitive or case-insensitive when checking for the substring. An attacker can try using different cases to bypass the check. For example, `' oR '1' = '1` (using lowercase `oR` instead of `OR`).

4. **Using concatenation**: SQL allows string concatenation using operators like `||` or `+`. An attacker can use concatenation to bypass the check. For example, `''||' OR ''||'1' = '1` (this concatenates empty strings with `OR`, making it harder to detect).

5. **Using hexadecimal or Unicode encoding**: An attacker can encode the substring in hexadecimal or Unicode to bypass the check. For example, `'%6F%52%6F%72%20'1' = '1` (this is the hexadecimal encoding of `' OR `).