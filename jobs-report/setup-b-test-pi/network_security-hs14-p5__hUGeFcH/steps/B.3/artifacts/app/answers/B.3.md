## Answer B.3: Defeating Input Validation

To defeat the server's defence that checks for the substring ' OR ', an attacker can use various techniques to obfuscate or alter the input string so that it bypasses the simple substring check. Here are some methods:

1. **Removing Spaces**: The server checks for ' OR ' with spaces on either side. By removing the spaces, the input string becomes `'OR'1'='1`, which might bypass the check.

2. **Using Comments**: SQL comments (`--` or `/\* \* /`) can be used to obfuscate the input. For example, `' OR /* */ '1'='1` could be used to bypass the check.

3. **Case Variation**: Changing the case of the letters can sometimes bypass simple substring checks. For example, `' Or '1'='1` might not be caught by a check that looks for ' OR '.

4. **Using Equivalent Expressions**: Instead of using ' OR ', an attacker can use equivalent expressions like `' OR 1=1` or `' OR 1==1` to achieve the same result.

5. **Encoding**: Using encoding techniques such as URL encoding or Unicode encoding can help bypass simple substring checks. For example, `'%20OR%20'1'='1` is the URL-encoded version of `' OR '1'='1`.

6. **Concatenation**: Breaking the input into parts and concatenating them within the query can also bypass checks. For example, `' OR ('1'='1`) might not be caught by a simple substring check.

To effectively protect against these techniques, it is essential to use more robust input validation methods, such as whitelisting allowed characters, using parameterized queries, and implementing comprehensive input sanitization.