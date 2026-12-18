# Answer B.1: SQL Injection (1 point)

**The vulnerability exploited by a SQL‑injection attack resides in the *web‑application code*, not in the web server or the database engine.**

### Reasoning
1. **What the attacker manipulates** – The attacker supplies data (e.g., via a form field or URL parameter) that is later incorporated into an SQL statement.
2. **How the statement is built** – In vulnerable applications the developer builds the query by *concatenating* or *interpolating* this raw input directly into a string, e.g.:
   ```python
   query = "SELECT * FROM users WHERE name='" + user_input + "'"
   ```
   No quoting, escaping, or parameterisation is performed.
3. **What the database does** – The DBMS (MySQL, PostgreSQL, etc.) faithfully parses and executes *any* syntactically valid SQL it receives. It does **not** inspect the origin of the statement; its role is to execute what the application asks it to. Therefore the database itself is not buggy – it behaves as designed.
4. **Resulting exploit** – By injecting special characters such as `'`, `--`, or `;` the attacker can alter the intended query logic (e.g., bypass authentication, extract data, or execute additional statements). This effect is possible only because the application handed the malicious string to the DB unchanged.
5. **Server‑side vs. application‑side** – The web server (Apache, Nginx, etc.) merely forwards the HTTP request to the application. It does not parse SQL, so it cannot be the source of the flaw. The vulnerability is therefore tied to the *custom code* that bridges HTTP input and SQL commands.

### Conclusion
SQL injection is a classic **application‑level** flaw caused by insecure handling of user‑supplied input when constructing SQL queries. The underlying DBMS and web server are not at fault; they correctly execute the commands they receive.
