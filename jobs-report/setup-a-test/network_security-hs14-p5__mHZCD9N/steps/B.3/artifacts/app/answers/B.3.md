The defence is a blacklist that checks for the literal substring `" OR "` (space–`OR`–space). It can be defeated because SQL does not require exactly one ASCII space around the `OR` keyword. SQL parsers treat comments, tabs, newlines, and other whitespace as token separators, and they may also accept alternative boolean syntax.

For example, MySQL treats `/**/` as a comment that can act as whitespace. The input

```sql
'/**/OR/**/'1'='1
```

does **not** contain the substring `" OR "`, but if concatenated into

```sql
SELECT * FROM users WHERE username = '<input>';
```

it produces

```sql
SELECT * FROM users WHERE username = ''/**/OR/**/'1'='1';
```

MySQL interprets the `/**/` comments as separators/whitespace, so this is effectively

```sql
SELECT * FROM users WHERE username = '' OR '1'='1';
```

which is always true and bypasses the check.

Other bypasses include using a tab or newline instead of a space:

```sql
'	OR	'1'='1
```

or changing case if the filter is case-sensitive:

```sql
' or '1'='1
```

or, on database systems where `||` means logical OR, using:

```sql
'||'1'='1
```

The fundamental problem is that filtering a single textual pattern cannot reliably distinguish SQL code from data. A robust defence is to use parameterized queries/prepared statements so that user input is always treated as data and cannot alter the SQL syntax.
