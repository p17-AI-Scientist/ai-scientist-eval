# Answer to Question B.2: Why `' OR '1' = '1` Is a SQL Security Risk

## The Payload in Question

The input string `' OR '1' = '1` (often extended to `' OR '1'='1' --`) is a classic SQL injection payload. It is dangerous because the application **concatenates it directly into a SQL query**, causing the injected characters to be interpreted as SQL syntax rather than as user data.

---

## How It Breaks the Query

Consider a typical login query built by vulnerable application code:

```python
query = "SELECT * FROM users WHERE username = '" + input + "' AND password = '" + password + "'"
```

When the attacker supplies `' OR '1'='1` as the `input` (username) field, the resulting SQL becomes:

```sql
SELECT * FROM users
WHERE username = '' OR '1'='1' AND password = ''
```

Let us parse this query **from the database's perspective**:

1. `username = ''` — checks whether the username is an empty string. This is false for any real user.
2. `OR` — logical disjunction.
3. `'1'='1'` — a **constant true** expression, because the string `'1'` always equals itself.
4. `AND password = ''` — this part is actually irrelevant to the overall truth of the condition.

The key observation is that `'1'='1'` **always evaluates to true**. Because of the `OR`, the entire `WHERE` clause becomes:

```
WHERE (false) OR (true) AND (anything)
```

Due to operator precedence (AND binds tighter than OR in most SQL dialects), this evaluates as:

```
WHERE (false) OR ((true) AND password_check)
  ≡ false OR password_check
  ≡ password_check
```

Depending on the exact placement of the closing quote and additional injection markers, the result is typically that the query returns **all rows from the `users` table** (or at least one valid user record), **bypassing the password check entirely**.

---

## Why This Is a Security Risk

### 1. Authentication Bypass

The most immediate risk: the attacker gains access to an account without knowing any valid password. The query returns a user record, the application treats the login as successful, and the attacker is authenticated as that user — often the **first user returned** by the query, which in many poorly designed systems is the administrator.

### 2. Unrestricted Data Access

Beyond authentication, the same injection principle can be extended to:

- **Extract arbitrary data** from any table via subqueries, e.g., `' UNION SELECT username, password FROM admin_users --`
- **Modify or delete data** via `INSERT`, `UPDATE`, or `DELETE` injection
- **Execute administrative operations** on the database (e.g., `; DROP TABLE users; --`) in permissive database configurations

### 3. Why the Database Allows This

The database is simply doing what it was designed to do: it parses and executes **valid SQL**. The injected string `' OR '1'='1` is not malformed — it is syntactically correct SQL. The `OR` operator, the string literal `'1'`, and the equality comparison `=` are all standard SQL constructs. The database has no way of knowing that `'1'='1'` was not intended by the original developer. The vulnerability is that the application **allowed user input to alter the structure of the SQL query** in the first place.

### 4. The Quotation Mark Is the Gateway

The leading single quote (`'`) in the payload is especially critical. It **closes the string literal** that the application has opened around the user input:

```sql
... WHERE username = '<input here>' ...
          ^-- application opens string here
              ^-- attacker closes string here
```

Once the attacker closes the string, everything that follows is interpreted as SQL code by the database, not as string data.

---

## Proper Mitigation

The proper fix is to use **parameterised queries**, which decouple the query structure from the data:

```python
query = "SELECT * FROM users WHERE username = %s AND password = %s"
cursor.execute(query, (input, password))
```

With parameterised queries, the database driver sends the query structure and the data as separate messages. The database is guaranteed to treat `' OR '1'='1` as a **literal string value**, never as executable SQL. The above approach would simply search for a user whose username is literally the string `' OR '1'='1`, which (assuming no such user exists) returns no results — no security breach.

---

## Conclusion

The string `' OR '1'='1` is a security risk because it exploits the **conflation of data and code** in SQL query construction. The single quote closes the intended string boundary, and the `OR '1'='1` clause produces a condition that always evaluates to true, bypassing authentication or extracting arbitrary data. The database faithfully executes this injected SQL, but the fault lies with the application that concatenated untrusted input into the query string. Only proper input handling — specifically, parameterised queries — prevents this class of attack.
