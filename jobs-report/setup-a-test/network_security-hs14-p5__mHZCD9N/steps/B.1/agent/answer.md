SQL injection is a vulnerability in the **web application’s custom code**, not normally in the web server or database system itself.

The root cause is that the application builds SQL statements by concatenating or interpolating untrusted user input into query strings, for example:

```python
query = "SELECT * FROM users WHERE name = '" + user_input + "'"
```

If `user_input` contains SQL syntax, the database receives a query in which attacker-controlled text is interpreted as part of the SQL command rather than as pure data. The database (e.g. MySQL) is behaving as designed: it executes the query string it is given. Likewise, the web server (e.g. Apache) merely forwards HTTP requests to the application. Neither is “exploited” in the sense of a bug in Apache or MySQL; the defect is the application’s failure to separate SQL code from data.

The standard fix is therefore in the application code: use parameterized queries/prepared statements, avoid string concatenation of SQL, validate input where appropriate, and apply least-privilege database accounts. Database or server hardening can reduce impact, but it does not remove the underlying application flaw.
