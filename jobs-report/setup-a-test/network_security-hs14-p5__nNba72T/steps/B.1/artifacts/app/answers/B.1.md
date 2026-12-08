SQL injection exploits a vulnerability in the **web application’s custom code**, not normally in the web server or database server itself.

The application takes untrusted input, such as a URL parameter or form field, and inserts it into a SQL query by string concatenation, for example:

```python
query = "SELECT * FROM users WHERE name = '" + user_input + "'"
```

If the application does not correctly validate, escape, or, preferably, parameterize that input, an attacker can supply characters such as `' OR '1'='1` and change the structure and meaning of the SQL statement. The database then executes what is effectively a different query than the programmer intended. The flaw is that the application fails to keep **SQL code** separate from **data**.

The web server and database server are generally functioning as designed: the web server passes requests to the application, and the database executes the SQL string it is given. Although server or database misconfigurations can worsen the impact of SQL injection, or exposed database features can make exploitation easier, the root cause is the application’s unsafe handling of user input. The standard defense is also in the application: use parameterized queries or prepared statements, plus appropriate validation and least-privilege database accounts.
