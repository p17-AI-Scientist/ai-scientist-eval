

The server's defense relies on a **blacklist filter** that checks for the specific substring `' OR '`. This approach is fundamentally flawed because it performs a lexical string match rather than a semantic analysis of the SQL command. The defense can be defeated by exploiting the discrepancy between the string-matching logic and the SQL parser.

**1. Case Sensitivity Exploitation**
The filter specifically targets the uppercase sequence `' OR '`. If the validation code is case-sensitive (e.g., `if "' OR '" in user_input:`), the attacker can bypass the check by using lowercase or mixed-case letters, such as `' or '` or `' oR '`. Since SQL keywords are case-insensitive by default, the database will execute the query identically, but the string check will fail to match the forbidden substring. For example, the input `' or '1' = '1` would bypass the check.

**2. SQL Comment Obfuscation**
The attacker can use SQL comment syntax to disrupt the character sequence detected by the filter. For instance, the input `' O/**/R '1' = '1` does not contain the substring `' OR '` (with a single space) because the space is replaced by the comment delimiter `/**/`. The database parser interprets the comment as whitespace, effectively executing the `OR` condition while the blacklist filter misses the pattern.

**3. Whitespace Variation**
The filter enforces a single space on either side. The attacker can utilize multiple spaces (e.g., `' O  R '1' = '1`) or URL encoding (e.g., `%20`) if the check is performed on the raw input before decoding, to bypass the exact substring match.

**Conclusion**
The defense fails because it attempts to block a specific *string pattern* rather than validating the *syntax* or separating *code from data*. The only robust solution is the use of parameterized queries.