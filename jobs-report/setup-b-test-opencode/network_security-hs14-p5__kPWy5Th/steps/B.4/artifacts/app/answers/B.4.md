## Question B.4 (1 point)

To defeat the server's defence that checks for the equals sign (`=`) in the input, an attacker can use various techniques to bypass this check. Here are some methods that can be employed:

1. **Using Different Comparison Operators**: Instead of using the equals sign, an attacker can use other comparison operators that achieve the same logical result. For example, using `<>` for "not equal to" or `LIKE` for pattern matching.

   Example:
   ```sql
   ' OR '1' <> '2
   ' OR 'a' LIKE 'a'
   ```

2. **Using Boolean Logic**: An attacker can use boolean logic to construct conditions that are always true or false without using the equals sign. For example, using `AND` and `OR` operators to build complex conditions.

   Example:
   ```sql
   ' OR 1=1 AND '1' = '1'
   ' OR 1=2 OR 'a' = 'a'
   ```

3. **Using Comments to Omit the Equals Sign**: SQL comments (`--`, `/* */`) can be used to omit the equals sign from the query. By inserting a comment after the single quote, the server might not detect the equals sign.

   Example:
   ```sql
   ''; OR '1' = '1
   ```

4. **Using Unicode or Encoded Characters**: Unicode or encoded characters can be used to represent the equals sign in a way that the server might not detect. For example, using Unicode characters for the equals sign or using URL encoding.

   Example:
   ```sql
   '%u003D' OR '1' = '1'
   ```

5. **Using Concatenation**: SQL string concatenation operators (e.g., `||`, `CONCAT`) can be used to build the equals sign in a way that the server might not detect. By breaking the equals sign into parts and concatenating them, the server's check can be bypassed.

   Example:
   ```sql
   '' || ' OR ''1' = '1'
   ```

### Conclusion

The server's defence can be defeated by using various techniques to bypass the simple check for the equals sign. These techniques include using different comparison operators, using boolean logic, using comments to omit the equals sign, using Unicode or encoded characters, and using concatenation. To mitigate these attacks, more robust input validation and sanitization techniques should be employed, such as using parameterized queries and comprehensive input validation.