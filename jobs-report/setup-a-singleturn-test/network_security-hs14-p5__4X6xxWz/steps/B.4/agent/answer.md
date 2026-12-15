Eve can defeat the equals sign check by using a different comparison operator that does not include an equals sign. For example, she can use the less than (`<`) or greater than (`>`) operators to create a condition that is always true. Here is an example of how she can modify the input string to bypass the check:

```sql
' OR '1' < '2
```

In this example, the condition `'1' < '2` is always true, so the SQL query will return all rows in the table. This allows Eve to bypass the authentication mechanism and gain unauthorized access to the web application.

Alternatively, Eve can use other SQL operators or functions that do not include an equals sign, such as `LIKE`, `IN`, or `EXISTS`, to create a condition that is always true. For example:

```sql
' OR 'a' LIKE 'a%
```

In this example, the condition `'a' LIKE 'a%'` is always true, so the SQL query will return all rows in the table.

By using these techniques, Eve can defeat the equals sign check and perform a successful SQL injection attack.
