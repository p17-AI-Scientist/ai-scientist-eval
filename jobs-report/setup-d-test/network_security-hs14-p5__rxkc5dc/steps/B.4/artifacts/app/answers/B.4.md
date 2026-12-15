To defeat the web service's check for the equals sign in the input, we can use a different approach to achieve the same logical condition without explicitly using the equals sign. One way to do this is by using the `LIKE` operator with a wildcard pattern that always matches.

For example, we can use the following payload:

```sql
' OR 'a' LIKE '%'
```

In this payload, the `LIKE` operator is used with the pattern `'%'`, which matches any string. This effectively creates a condition that is always true, similar to `'1' = '1'`. By using the `LIKE` operator, we bypass the check for the equals sign while still achieving the desired logical condition.

Another approach is to use the `RLIKE` or `REGEXP` operator with a regular expression that always matches. For example:

```sql
' OR 'a' RLIKE '.*'
```

In this payload, the regular expression `.*` matches any string, so the condition is always true. This also bypasses the check for the equals sign.

These techniques allow us to defeat the web service's check for the equals sign while still being able to manipulate the SQL query logic to our advantage. It is important to note that these techniques are for educational purposes only and should not be used for malicious activities.