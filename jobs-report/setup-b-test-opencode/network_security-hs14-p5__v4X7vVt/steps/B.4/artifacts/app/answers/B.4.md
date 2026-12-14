## Question B.4 (1 point)

To defeat the server's defense that checks for the equals sign (`=`) in the input, an attacker can use various techniques to bypass this check. Here are some methods that can be employed:

1. **Using Different Comparison Operators**: The server's defense looks for the equals sign. An attacker can use different comparison operators that achieve the same result but do not contain the equals sign. For example, they can use the `LIKE` operator or other comparison operators supported by SQL.
   
   Example:
   ```sql
   ' OR '1' LIKE '1
   ```

2. **Using Boolean Logic**: An attacker can use boolean logic to construct a condition that always evaluates to true without using the equals sign. For example, they can use the `AND` or `OR` operators in combination with other conditions.
   
   Example:
   ```sql
   ' OR 1 > 0
   ```

3. **Using String Functions**: SQL provides various string functions that can be used to compare strings without using the equals sign. For example, an attacker can use the `SUBSTRING` function to compare parts of a string.
   
   Example:
   ```sql
   ' OR SUBSTRING('a', 1, 1) = 'a
   ```

4. **Using Comments to Obfuscate**: An attacker can use SQL comments to obfuscate the SQL command and bypass the equals sign check. For example, they can split the equals sign into parts and comment out the middle part.
   
   Example:
   ```sql
   ' OR '1' /*comment*/ = '1
   ```

5. **Using Hexadecimal or Unicode Encoding**: An attacker can encode the equals sign in hexadecimal or Unicode to bypass the simple string check. For example, the equals sign can be represented as `%3D` in hexadecimal or `\u003D` in Unicode.
   
   Example:
   ```sql
   ' OR '1'%3D'1
   ```

In summary, the server's defense can be defeated by using different comparison operators, boolean logic, string functions, comments to obfuscate, and hexadecimal or Unicode encoding. These techniques can help an attacker bypass the equals sign check and execute malicious SQL commands.