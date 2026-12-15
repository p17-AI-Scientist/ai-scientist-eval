# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 2

# Question B: SQL Injection

## Question B.1 (1 point)

Does SQL injection exploit a vulnerability in the web application code (custom code) or in the web server/database (eg. Apache/MySQL)? Explain your answer.

## How to submit

Write your complete answer to `/app/answers/B.1.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 2

# Answer: SQL Injection

SQL injection exploits a vulnerability in the **web application code (custom code)**, *not* in the web server or database.

## Explanation

### What SQL Injection Is

SQL injection (SQLi) occurs when a web application constructs SQL queries by directly embedding user-supplied input into the query string — typically through string concatenation or unescaped interpolation — without adequate validation or sanitization. An attacker crafts input that, when embedded into the query, alters its intended logic. For example:

```php
// Vulnerable application code (custom code flaw)
$query = "SELECT * FROM users WHERE username = '" . $_GET['username'] . "'";
```

If an attacker supplies `' OR '1'='1` as the `username` parameter, the resulting query becomes:

```sql
SELECT * FROM users WHERE username = '' OR '1'='1';
```

This returns all rows, bypassing authentication.

### Why the Vulnerability Is in the Application Code, Not the Server or Database

1. **The web server is agnostic to SQL.** Servers such as Apache or Nginx merely handle HTTP request routing and do not interpret, construct, or execute SQL statements. They are not involved in query generation at all.

2. **The database engine is a faithful executor, not the source of the flaw.** Databases like MySQL, PostgreSQL, or SQLite execute the SQL they are given. The vulnerability is not that the database processes malicious input — it is that the application passes *malformed SQL* (with attacker-controlled syntax injected into it) to the database in the first place. The database faithfully parses and executes whatever valid SQL it receives.

3. **The root cause is the application's failure to separate data from code.** SQL injection is a classic violation of the principle of separating data from executable instructions. The application treats user input as executable SQL *code* rather than as *data*. This is a design and implementation error in the custom application logic.

4. **The fix is in the application layer, not in the server or database.** The vulnerability is mitigated by using *parameterized queries* (prepared statements) or stored procedures, which ensure that user input is always treated as data — never as part of the SQL syntax. This is an application-code concern. The underlying web server and database remain perfectly secure when used correctly.

### Conclusion

SQL injection is an **application-layer vulnerability** (classified as CWE-89: SQL Injection) that arises from flaws in custom code. The web server and database are not exploited; rather, the application's insecure handling of user input causes it to inadvertently construct and execute attacker-controlled SQL.

## Earlier part 3

## Question B.2 (1 point)

Why are input strings such as `' OR '1' = '1` a security risk for SQL if not properly checked?

## How to submit

Write your complete answer to `/app/answers/B.2.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 3

# B.2 — SQL Injection via `' OR '1' = '1`

## Explanation

The string `' OR '1' = '1` is a **SQL injection** payload. It is a security risk because, when user-supplied input is concatenated directly into an SQL query string without sanitisation or parameterisation, the injected fragment can **alter the logical structure of the query**, causing unintended behaviour.

## Concrete mechanism

Consider a typical authentication query that an application might build by string concatenation:

```sql
SELECT * FROM users
WHERE username = '<input_username>' AND password = '<input_password>';
```

If an attacker supplies the input `' OR '1' = '1` for *either* the username or password field, the resulting query becomes:

```sql
SELECT * FROM users
WHERE username = '' OR '1' = '1' AND password = '<password>';
-- or equivalently (depending on field):
WHERE username = '<username>' AND password = '' OR '1' = '1';
```

The expression `'1' = '1'` is a **tautology** — it always evaluates to `TRUE`. Due to SQL's logical operator precedence (`AND` binds tighter than `OR`), the `OR` effectively **short-circuits** the entire `WHERE` clause to `TRUE`, returning **all rows** from the `users` table (or, in the case of an authentication check, granting access to the first user). This allows the attacker to **bypass authentication** entirely.

## Why this is dangerous

1. **Authentication bypass**: As shown above, the attacker can log in as any user (often the first/administrative account) without knowing valid credentials.
2. **Data exfiltration**: Beyond authentication, similar injection techniques can be used with `UNION SELECT` or error-based methods to read, modify, or delete arbitrary data from the database.
3. **Escalation**: Depending on database permissions, an attacker may execute administrative commands, access the operating system, or pivot to other systems.

## Root cause and mitigation

The root cause is **improper handling of user input** — specifically, building SQL queries by string concatenation or interpolation. The standard mitigations are:

- **Parameterised queries (prepared statements)**: The database treats input values as data, not as part of the query syntax, making injection impossible.
- **Input validation and sanitisation**: Rejecting or escaping special characters such as single quotes, though this is a secondary defence and is brittle compared to parameterisation.
