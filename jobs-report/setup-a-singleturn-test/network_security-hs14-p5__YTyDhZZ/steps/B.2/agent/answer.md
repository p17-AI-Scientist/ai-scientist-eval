**Answer to Question B.2**  

The string  

```
' OR '1' = '1
```  

is dangerous in an SQL‑based web application because, when it is concatenated unchecked into an SQL statement, it can alter the logical structure of the query and turn a **conditional filter** into a **tautology**. The result is that the database returns rows that should be filtered out, allowing the attacker to bypass authentication, retrieve unauthorized data, or otherwise subvert the intended access control.  

Below is a step‑by‑step explanation of why this occurs.

---

### 1. How the string is typically introduced  

Most web applications obtain user‑supplied data (e.g., a username or password) from an HTML form and then embed that data directly into an SQL statement, for example:

```sql
SELECT * FROM users
WHERE username = '<USERNAME>' AND password = '<PASSWORD>';
```

If the programmer builds the query by simple string concatenation (or interpolation) and does **not** escape or parameterise the inputs, the literal value entered by the user becomes part of the SQL text that the database parses.

---

### 2. Substituting the malicious payload  

Assume the attacker supplies the following value for the **password** field:

```
' OR '1' = '1
```

The resulting query (after naïve concatenation) becomes:

```sql
SELECT * FROM users
WHERE username = 'alice.muster@gmail.com' AND password = '' OR '1' = '1';
```

Notice how the original predicate `password = '<PASSWORD>'` is broken into two parts:

* `password = ''` – a comparison that will **never** be true for a legitimate password.
* `OR '1' = '1'` – a **constant expression** that is always true.

Because the SQL `WHERE` clause evaluates the whole expression, the **OR** operator makes the entire condition true whenever `'1' = '1'` holds (which is always). Thus the `WHERE` clause reduces to:

```sql
WHERE username = 'alice.muster@gmail.com' AND (FALSE OR TRUE)
```

which simplifies to:

```sql
WHERE username = 'alice.muster@gmail.com';
```

The password check is completely bypassed.

---

### 3. Logical effect: a tautology  

The fragment `'1' = '1'` is a **tautology**—a statement that is true for all possible database states. By injecting a tautology into a conditional expression, the attacker forces the database to ignore the intended restriction (e.g., a password check). This is the essence of **SQL injection**: the attacker injects syntactically valid SQL that changes the semantics of the original query.

---

### 4. Consequences of the tampered query  

Depending on the surrounding code, the consequences may include:

| Situation | Result after injection |
|-----------|------------------------|
| **Authentication** (SELECT * FROM users WHERE username = … AND password = …) | Login succeeds without knowing the real password. |
| **Data retrieval** (SELECT * FROM orders WHERE customer_id = …) | All rows are returned, leaking information about other customers. |
| **Data manipulation** (UPDATE accounts SET balance = … WHERE user_id = …) | The `WHERE` clause may become a tautology, causing the update to affect *all* rows. |
| **Privilege escalation** (DELETE FROM admin_log WHERE admin_id = …) | All admin logs are removed, hiding malicious activity. |

Thus a single unchecked string can compromise confidentiality, integrity, and availability.

---

### 5. Why the string itself is a risk  

* **It contains SQL syntax** (`'`, `OR`, `=`) that the parser interprets as part of the query rather than as literal data.
* **It is crafted to close the preceding string literal** (`'`) and introduce a new logical clause (`OR …`), thereby *breaking* the intended structure.
* **It uses a condition that evaluates to true regardless of the database contents**, guaranteeing the attacker’s desired outcome.

If the application had **validated** the input (e.g., rejected characters such as the single‑quote or keywords like `OR`) **or**—preferably—**used parameterised statements** (prepared statements) that send the user value to the database separate from the SQL code, the injected characters would be treated as data, not as executable syntax, and the attack would fail.

---

### 6. Summary  

The string `' OR '1' = '1` is a security risk because it exploits the lack of proper input handling to inject a permanent true condition (`'1'='1`) into an SQL statement. This changes the semantics of the query, typically turning a restrictive predicate into an always‑true condition, allowing the attacker to bypass authentication, retrieve data they should not see, or otherwise manipulate the database. Proper defensive measures—input validation, escaping, and, most importantly, the use of parameterised queries—prevent the database from interpreting user‑supplied text as part of its command language.
