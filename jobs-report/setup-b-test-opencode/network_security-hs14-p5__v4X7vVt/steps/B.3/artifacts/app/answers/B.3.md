## Question B.3 (1 point)

To defeat the server's defense that checks for the substring ' OR ' (OR with a space on either side) in the input, an attacker can use various techniques to bypass this simple check. Here are some methods that can be employed:

1. **Using Different Spacing or Characters**: The server's defense looks for the exact substring ' OR '. An attacker can bypass this check by using different spacing or characters. For example, they can use tabs, newlines, or other whitespace characters instead of spaces. They can also use comments to break up the substring.
   
   Example:
   ```sql
   '/*space*/OR/*space*/'1' = '1
   ```

2. **Using String Concatenation**: SQL allows string concatenation using operators like `||` or `+`. An attacker can use these operators to concatenate parts of the SQL command, making it harder to detect the substring ' OR '.
   
   Example:
   ```sql
   ' OR '1' = '1
   ```
   can be rewritten as:
   ```sql
   ' OR' || ' ' || '1' = '1
   ```

3. **Using Hexadecimal or Unicode Encoding**: An attacker can encode the substring ' OR ' in hexadecimal or Unicode to bypass the simple string check. For example, the space character can be represented as `%20` in hexadecimal or `\u0020` in Unicode.
   
   Example:
   ```sql
   '%27%20OR%20%271%27%20=%20%271
   ```

4. **Using Case Variations**: The server's defense might be case-sensitive. An attacker can use different cases for the substring ' OR ' to bypass the check.
   
   Example:
   ```sql
   ' Or '1' = '1
   ```

5. **Using Comments to Obfuscate**: An attacker can use SQL comments to obfuscate the SQL command and bypass the substring check. For example, they can split the substring ' OR ' into parts and comment out the spaces.
   
   Example:
   ```sql
   ' OR'--space--'1' = '1
   ```

In summary, the server's defense can be defeated by using different spacing or characters, string concatenation, hexadecimal or Unicode encoding, case variations, and comments to obfuscate the SQL command. These techniques can help an attacker bypass the simple substring check and execute malicious SQL commands.