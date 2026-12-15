# Answer to Question B.1  

SQL‑injection is **not** a flaw in the web server (e.g. Apache) nor in the database engine (e.g. MySQL) themselves.  
It is a vulnerability **in the application’s own code** that builds SQL statements from user‑supplied data without proper validation or escaping.

* **Why the database engine is not at fault** – The database simply executes the text of the command it receives.  
  If the command contains a malicious `SELECT … WHERE … OR 1=1` clause, the engine will honor it because the SQL grammar is valid. The engine does not know whether the statement was intended by the programmer or forged by an attacker.

* **Why the web server is not at fault** – The web server’s job is to receive HTTP requests and forward them to the application (or a WSGI/CGI handler). It does not parse or interpret the SQL that the application later sends to the database.

* **Where the vulnerability resides** – The problem occurs in the **application layer** when it concatenates or interpolates raw input into a query string, e.g.

  ```python
  cursor.execute("SELECT * FROM users WHERE name = '" + user_input + "'")
  ```

  If `user_input` is `"admin' OR '1'='1"` the final query becomes

  ```sql
  SELECT * FROM users WHERE name = 'admin' OR '1'='1'
  ```

  which always evaluates to true and yields unauthorized data. The root cause is the programmer’s failure to use parameterised queries (prepared statements) or proper sanitisation/escaping.

* **Conclusion** – SQL injection exploits a **logic/implementation error in the application code** that allows attacker‑controlled data to alter the structure of the SQL command. The underlying server software and DBMS operate as designed; they merely execute the malformed query supplied by the vulnerable application.
