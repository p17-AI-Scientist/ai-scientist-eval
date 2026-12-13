## Question B.3 (1 point)

To defeat the server's defence that checks for the substring `' OR ` in the input, an attacker can use various techniques to bypass this simple check. Here are some methods that can be employed:

1. **Using Different Spacing or Characters**: The server checks for `' OR ` with a space on either side. An attacker can use different spacing or characters to bypass this check. For example, using tabs or newlines instead of spaces, or omitting spaces altogether.

   Example:
   ```sql
   ' OR\t'1' = '1
   'OR\n'1' = '1'
   'OR'1' = '1'
   ```

2. **Using Comments to Break the String**: SQL comments (`--`, `/* */`) can be used to break the string and bypass the check. By inserting a comment after the single quote, the server might not detect the `' OR ` substring.

   Example:
   ```sql
   ''; OR '1' = '1
   ```

3. **Using Unicode or Encoded Characters**: Unicode or encoded characters can be used to represent spaces or other characters in a way that the server might not detect. For example, using Unicode characters for spaces or using URL encoding.

   Example:
   ```sql
   '%u0020OR%u0020'1' = '1'
   ```

4. **Using Concatenation**: SQL string concatenation operators (e.g., `||`, `CONCAT`) can be used to build the `' OR ` substring in a way that the server might not detect. By breaking the substring into parts and concatenating them, the server's check can be bypassed.

   Example:
   ```sql
   '' || ' OR ''1' = '1'
   ```

5. **Using Case Variations**: Changing the case of the characters can sometimes bypass simple substring checks. For example, using `oR` instead of `OR`.

   Example:
   ```sql
   ' oR '1' = '1'
   ```

### Conclusion

The server's defence can be defeated by using various techniques to bypass the simple substring check for `' OR `. These techniques include using different spacing or characters, using comments to break the string, using Unicode or encoded characters, using concatenation, and using case variations. To mitigate these attacks, more robust input validation and sanitization techniques should be employed, such as using parameterized queries and comprehensive input validation.