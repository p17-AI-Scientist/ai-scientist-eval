# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 3

## Question B.2 (1 point)

Why are input strings such as `' OR '1' = '1` a security risk for SQL if not properly checked?

## How to submit

Write your complete answer to `/app/answers/B.2.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 3

# Question B.2

**Why are input strings such as `' OR '1' = '1` a security risk for SQL if not properly checked?**

---

### Reasoning

1. **SQL syntax injection**
   - A string like `' OR '1' = '1` contains SQL operators (`OR`) and a comparison that is always true (`'1' = '1`).
   - When the application builds a query by concatenating the raw user input, e.g.
     ```sql
     SELECT * FROM users WHERE username = '" + userInput + "' AND password = '" + passwordInput + "';
     ```
     the injected text becomes part of the `WHERE` clause.

2. **Logical alteration of the query**
   - The injected `OR '1'='1` turns the original condition into
     ```sql
     WHERE username = '' OR '1'='1' AND password = ''
     ```
   - Because `'1'='1'` evaluates to true for every row, the `WHERE` clause no longer filters the result set; it returns **all** rows.

3. **Authentication bypass**
   - In a login query, the attacker can supply the payload as the username (or password) field.  The database evaluates the condition as true, so the query returns a user record without needing a correct password.  The application treats this as a successful login.

4. **Potential data leakage or modification**
   - Beyond authentication, similar injections can be used to:
     * Retrieve confidential data from other tables (`UNION SELECT …`).
     * Delete or update records (`; DROP TABLE users; --`).
     * Execute arbitrary database commands if the DBMS permits multiple statements.

5. **Root cause: lack of input validation / sanitisation**
   - If the application does not **parameterise** the query (prepared statements) or does not **escape** special characters, the raw input is interpreted as SQL code rather than literal data.
   - Proper checking involves:
     * Using prepared statements with placeholders.
     * Escaping characters like single quotes when concatenation is unavoidable.
     * Validating that input conforms to expected formats (e.g., only alphanumeric usernames).

---

### Conclusion

The string `' OR '1' = '1` is a classic **SQL‑injection payload**.  When inserted unchecked into a query, it injects an always‑true logical expression that defeats the intended predicate, allowing an attacker to bypass authentication, expose data, or manipulate the database.  The risk arises because the application fails to treat user input as data rather than executable SQL.
