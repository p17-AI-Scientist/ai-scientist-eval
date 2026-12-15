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