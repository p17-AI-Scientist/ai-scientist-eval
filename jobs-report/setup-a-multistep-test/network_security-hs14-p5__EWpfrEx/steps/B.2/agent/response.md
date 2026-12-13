

Input strings such as `' OR '1' = '1` are a security risk because they exploit the **conflation of data and code** in dynamically constructed SQL queries, fundamentally altering the database's execution logic.

**Rigorous Reasoning:**

1. **Syntax Breaking & Delimiter Exploitation:**  
   SQL queries typically wrap string literals in single quotes. An attacker's payload begins with `'`, which terminates the application's intended string early. This shifts the remaining characters from being interpreted as data to being interpreted as executable SQL syntax.

2. **Tautology Injection:**  
   The appended ` OR '1' = '1` introduces a logical condition that is mathematically always true. When combined with the original `WHERE` clause via an `OR` operator, the entire condition evaluates to `TRUE` regardless of the actual input or stored credentials. For example, a login query:
   ```sql
   SELECT * FROM users WHERE username = '' OR '1' = '1' AND password = '...';
   ```
   will return the first user record, effectively bypassing authentication.

3. **Query Logic Alteration:**  
   SQL engines execute syntactically valid commands blindly. Once the injection succeeds, the database does not validate the attacker's intent; it simply executes the modified statement. Attackers often append comments (`--` or `#`) to neutralize trailing syntax (e.g., the original closing quote or additional filters), preventing syntax errors while ensuring the tautology dominates the logic.

**Security Consequence:**  
Because the injected condition forces the query to return unintended results, it leads directly to **authentication bypass**, **unauthorized data enumeration**, or **data manipulation**. The core risk is that the database processes user-supplied input as program code, allowing trivial logical overrides that compromise confidentiality, integrity, and availability. Proper input validation, parameterized queries, or ORM frameworks are required to maintain strict separation between data and executable SQL logic.