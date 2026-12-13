

The server's defense relies on **static string matching** (a blacklist approach), which is brittle and easily defeated by exploiting the flexibility of the SQL syntax.

**Rigorous Reasoning:**

1.  **Case Insensitivity:**  
    SQL keywords are generally case-insensitive. If the server's check is case-sensitive (e.g., `input.find("' OR '")`), the attacker can simply use lowercase characters.
    *   *Defense Check:* `"' OR '"`
    *   *Payload:* `' or '1' = '1`  
    *   *Result:* The payload contains `' or '` but not `' OR '`, bypassing the check while remaining syntactically valid SQL.

2.  **Whitespace Insensitivity:**  
    SQL parsers are whitespace-agnostic; they ignore spaces between tokens. The defense looks for the specific pattern `' OR '` (with spaces). The attacker can compress the whitespace.
    *   *Defense Check:* `"' OR '"`
    *   *Payload:* `'OR'1'='1` (or even `''OR''1'='1` depending on quote escaping)  
    *   *Result:* By removing the spaces around `OR`, the substring `' OR '` is not found, but the database still interprets `OR` as a logical operator.

3.  **Comment Injection (Obfuscation):**  
    If the filter attempts to be more complex (e.g., checking for `'OR'`), an attacker can use SQL comments to break up the keyword string so it doesn't appear as a contiguous substring in the source code, though the database ignores the comments.
    *   *Payload:* `'/**/OR/**/'1'='1`

**Conclusion:**  
The defense is defeated because **application-layer string matching** cannot accurately mimic the complex parsing rules of the SQL engine. By leveraging the case-insensitive and whitespace-insensitive nature of SQL, an attacker can generate a valid payload that triggers the same logical behavior (bypassing authentication or filtering) without matching the forbidden literal substring.