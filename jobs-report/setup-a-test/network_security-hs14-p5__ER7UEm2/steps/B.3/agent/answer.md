```markdown
The defence is a blacklist that checks for one exact syntactic form, `' OR '`. It can be defeated because SQL ignores differences in case, allows comments and other whitespace characters, and recognizes several equivalent boolean expressions. The server’s check is therefore not a reliable boundary between SQL code and data.

For example, if the unsafe query is

```sql
SELECT * FROM users
WHERE username = '$username' AND password = '$password';
```

the checked input

```text
' OR '1' = '1
```

is rejected because it contains `' OR '`. But SQL comments can be used as token separators. The input

```text
'/**/OR/**/'1'='1
```

does not contain the substring `' OR '` with a literal space on both sides, yet it is interpreted by many SQL databases as

```sql
username = '' OR '1'='1'
```

which is always true. Similarly, because SQL keywords are case-insensitive, the input

```text
'/**/oR/**/'1'='1
```

also bypasses a case-sensitive check for `' OR '`.

Tabs or newlines work as well if the check only looks for an ordinary space character:

```text
'	OR	'1'='1
```

where the separator characters are tab characters, not spaces. Other equivalent forms include using the logical OR operator `||` where supported, e.g.

```text
'||'1'='1
```

or using a different SQL construct such as `UNION SELECT` to alter the query without writing `OR` at all.

Thus a substring filter fails because it attempts to recognize malicious SQL syntactically, while SQL has many semantically equivalent encodings. The correct defence is to use prepared statements with bound parameters, so that user input can never be parsed as SQL syntax.
```
