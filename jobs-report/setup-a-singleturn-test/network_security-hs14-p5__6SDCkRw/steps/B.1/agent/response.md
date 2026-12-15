

SQL injection exploits a vulnerability in the web application code (custom code), not in the web server or database software.

**Explanation:**
SQL injection occurs when an application constructs SQL queries by directly concatenating or interpolating unsanitized user-supplied input into the query string. The underlying database management system (DBMS) and web server are designed to execute the exact SQL statements they receive; they do not inherently validate the trustworthiness of the query's structure. The vulnerability arises solely from the application developer's failure to implement secure coding practices, such as using parameterized queries (prepared statements) or properly escaping/sanitizing user inputs. Therefore, the flaw lies exclusively in the custom application logic that improperly handles and embeds user data before sending the query to the database.