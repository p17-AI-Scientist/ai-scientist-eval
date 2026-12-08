```markdown
SQL injection exploits a vulnerability in the **web application code** (the custom code), not in the web server or database system itself.

The flaw is that the application constructs SQL queries by concatenating untrusted user input into query strings, or otherwise fails to separate SQL code from data. For example, unsafe code such as

```python
query = "SELECT * FROM users WHERE name = '" + user_input + "'"
```

allows an attacker to inject SQL syntax through `user_input`. The database then executes the resulting query because it cannot distinguish the attacker's injected SQL from the application's intended SQL.

Apache/MySQL (or similar servers/databases) are not inherently vulnerable in this scenario. Databases provide safe mechanisms such as prepared statements with bound parameters and proper escaping APIs. SQL injection occurs when the application fails to use these mechanisms correctly. Therefore, the root cause is improper input handling and unsafe query construction in the application code.
```
