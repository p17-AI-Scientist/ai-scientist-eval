# Question B.3: SQL Injection

To defeat the server's defense that checks for the substring ' OR ' (OR with a space on either side) in the input, an attacker can use various techniques to obfuscate or bypass the detection mechanism. Here are some methods that can be employed:

1. **Using Different Spacing or Characters**: The attacker can use different spacing or characters to avoid the exact substring match. For example, instead of using a space, the attacker can use tabs, newlines, or other whitespace characters. They can also use comments to break up the substring:
```sql
' OR\t'1'\t='1
' OR/*space*/'1'/*space*/='1'
```

2. **Using Unicode or Hexadecimal Encoding**: The attacker can use Unicode or hexadecimal encoding to represent the characters in the substring. For example, the space character can be represented as %20 in hexadecimal or \u0020 in Unicode:
```sql
' OR\u0020'1'\u0020='1'
' OR%20'1'%20='1'
```

3. **Using Concatenation**: The attacker can use SQL string concatenation functions to build the substring dynamically. For example, in MySQL, the concatenation operator is `||` or `CONCAT`:
```sql
' OR'||' '||'1'||'='||'1'
' OR CONCAT(' ', '1', '=', '1')
```

4. **Using Case Variations**: The attacker can use different case variations to avoid the exact substring match. For example, using `or` instead of `OR`:
```sql
' or '1' = '1'
```

5. **Using Comments to Break Up the Substring**: The attacker can use SQL comments to break up the substring and make it harder to detect. For example:
```sql
' OR '1' = '1'--
' OR '1' = '1'/*
' OR '1' = '1*/
```

6. **Using Alternative SQL Syntax**: The attacker can use alternative SQL syntax or functions that achieve the same result but do not contain the substring ' OR '. For example, using the `LIKE` operator or the `BETWEEN` clause:
```sql
' OR 1 LIKE 1
' OR 1 BETWEEN 1 AND 1
```

By employing these techniques, an attacker can bypass the server's defense and successfully inject malicious SQL code.