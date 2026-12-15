To defeat the server's defence that checks for the substring ' OR ', an attacker can use various techniques to bypass this simple filter. Here are a few methods:

1. **Using different whitespace characters**: The server checks for ' OR ' with a space on either side. However, spaces can be represented by other whitespace characters such as tabs (`\t`), newlines (`\n`), or Unicode spaces. For example:
   ```sql
   ' OR	'1' = '1
   ```
   or
   ```sql
   '\nOR\n'1' = '1
   ```

2. **Using comments to break up the substring**: SQL comments (`--`, `/* */`) can be used to break up the ' OR ' substring so that the filter does not detect it. For example:
   ```sql
   ''' OR /* */'1' = '1
   ```
   or
   ```sql
   ''' OR --'1' = '1
   ```

3. **Using case variation**: The filter might be case-sensitive. Using different cases can help bypass the filter. For example:
   ```sql
   ' Or '1' = '1
   ```
   or
   ```sql
   ' oR '1' = '1
   ```

4. **Using alternative expressions**: Instead of using ' OR ', an attacker can use other expressions that achieve the same logical result. For example:
   ```sql
   ''' OR '' = '
   ```
   or
   ```sql
   ''' OR 1=1--
   ```

5. **Using hexadecimal or Unicode encoding**: The input can be encoded in hexadecimal or Unicode to evade the filter. For example, the ' OR ' substring can be encoded as:
   ```sql
   '%27%20OR%20%271%27%20%3D%20%271
   ```
   or using Unicode encoding.

By using these techniques, an attacker can bypass the simple ' OR ' substring filter and perform SQL injection attacks. This highlights the importance of using more robust input validation and parameterized queries to prevent SQL injection.
