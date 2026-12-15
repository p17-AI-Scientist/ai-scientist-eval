# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 2

# Question B: SQL Injection

## Question B.1 (1 point)

Does SQL injection exploit a vulnerability in the web application code (custom code) or in the web server/database (eg. Apache/MySQL)? Explain your answer.

## How to submit

Write your complete answer to `/app/answers/B.1.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 2

SQL injection exploits a vulnerability in the web application code (custom code), not in the web server/database (e.g., Apache/MySQL). This is because SQL injection occurs when user input is incorrectly filtered for string literal escape characters and thus not properly escaped. The vulnerability lies in the web application code's failure to properly escape and validate user input before using it in database queries. Therefore, the responsibility for preventing SQL injection lies with the developers of the web application, who must ensure that user input is properly sanitized and validated.

## Earlier part 3

## Question B.2 (1 point)

Why are input strings such as `' OR '1' = '1` a security risk for SQL if not properly checked?

## How to submit

Write your complete answer to `/app/answers/B.2.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 3

SQL injection is a code injection technique that might destroy your database. It is one of the most common web hacking techniques.

The input string `' OR '1' = '1` is dangerous because it can alter the structure of an SQL query in a way that bypasses authentication and authorization mechanisms. Here's a breakdown of why this is a security risk:

1. **Altering Query Logic**: The string `' OR '1' = '1` can be injected into an SQL query to change its logic. For example, consider a login query that looks like this:
   ```sql
   SELECT * FROM users WHERE username = '[user_input]' AND password = '[user_input]';
   ```
   If the user input is `' OR '1' = '1`, the query becomes:
   ```sql
   SELECT * FROM users WHERE username = '' OR '1' = '1' AND password = '' OR '1' = '1';
   ```
   The condition `'1' = '1'` is always true, so the query will return all rows from the users table, effectively bypassing the login mechanism.

2. **Unauthorized Access**: By injecting such strings, an attacker can gain unauthorized access to the database. They can retrieve, modify, or delete data without proper authentication.

3. **Data Manipulation**: SQL injection can be used to manipulate data in the database. An attacker can insert, update, or delete records, leading to data corruption or loss.

4. **Database Compromise**: In severe cases, SQL injection can be used to execute administrative operations on the database, such as shutting down the DBMS, or retrieving data from other tables not intended to be displayed.

To mitigate this risk, it is crucial to properly check and sanitize user input. This can be done through various methods such as using prepared statements with parameterized queries, input validation, and escaping user input.

## Earlier part 4

## Question B.3 (1 point)

Suppose that the web service checks for the occurrence of the substring ' OR ' (OR with a space on either side) in the input, so that an input string such as `' OR '1' = '1` would be caught and rejected. How can the server's defence be defeated?

## How to submit

Write your complete answer to `/app/answers/B.3.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 4

The server's defense can be defeated by using a variation of the SQL injection payload that does not include the substring ' OR ' with spaces on either side. One way to achieve this is by using different whitespace characters or by concatenating strings in a way that bypasses the check.

For example, the payload could be modified as follows:

```sql
'||'1'='1
```

In this payload, the double pipe (`||`) is used as a logical OR operator instead of the word `OR`. This bypasses the server's check for the substring ' OR ' with spaces on either side. The condition `'1'='1'` is always true, so the query will return all rows from the users table, effectively bypassing the login mechanism.

Another way to defeat the server's defense is by using comments to break up the substring ' OR ':

```sql
' OR /* */ '1'='1
```

In this payload, the comment `/* */` is used to break up the substring ' OR ' so that it is not detected by the server's check. The condition `'1'='1'` is again always true, allowing the attacker to bypass the login mechanism.

It is important to note that these are just examples, and the actual payload used would depend on the specific implementation of the web service and the database being used. Additionally, these techniques are for educational purposes only and should not be used for malicious activities.
