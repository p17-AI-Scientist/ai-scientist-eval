The check rejects only the character `=`, but SQL does not need `=` to express a true condition. Many other SQL operators can create a tautology, for example `LIKE`, `IN`, `BETWEEN`, `IS`, `<`, `>`, `<>`, or simply a nonzero numeric value treated as true.

For example, if the query is built as

```sql
SELECT * FROM users WHERE username = '<input>' AND password = '<pass>';
```

the input

```sql
' OR 1 -- 
```

contains no equals sign and produces

```sql
SELECT * FROM users WHERE username = '' OR 1 -- ' AND password = '<pass>';
```

In MySQL, `-- ` starts a comment, so the rest of the original query is ignored. The condition becomes `username = '' OR 1`, which is always true. This can bypass authentication or return unintended rows.

Equally, an input such as

```sql
' OR '1' LIKE '1' -- 
```

contains no `=`, but after concatenation it yields a condition equivalent to `username = '' OR '1' LIKE '1'`, which is true.

If the earlier `' OR '` filter is also present, the same idea can be combined with whitespace/comment tricks, e.g.:

```sql
'/**/OR/**/1-- 
```

or

```sql
'/**/OR/**/'1'LIKE'1'-- 
```

which do not contain the literal substring `' OR ` or `=` but are still parsed by MySQL as containing the `OR` operator.

The fundamental problem is that blacklisting one character cannot prevent SQL injection: SQL has many equivalent ways to write a logically true expression. The correct defence is to use parameterized queries/prepared statements, so that input is always treated as data rather than as SQL syntax.
