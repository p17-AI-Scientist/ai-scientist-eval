## Question B.1 (1 point)

SQL injection exploits a vulnerability in the web application code (custom code), not in the web server or database software (e.g., Apache, MySQL). The vulnerability occurs when the web application code does not properly sanitize or validate user input before using it in SQL queries. This allows an attacker to insert or "inject" malicious SQL code into a query, which can then be executed by the database.

The web server and database software are designed to execute SQL queries, but it is the responsibility of the web application code to ensure that the queries are safe and do not contain malicious code. Therefore, the vulnerability is in the web application code, not in the web server or database software itself.