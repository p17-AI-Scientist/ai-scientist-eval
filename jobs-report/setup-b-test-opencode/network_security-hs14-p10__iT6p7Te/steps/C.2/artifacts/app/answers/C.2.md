# Answer to Question C.2: Preventing HTML Inclusion

The administrators of lessfriendly.com can prevent Eve from including HTML content in her profile through several methods:

1. **Server-Side Validation**:
   - Implement server-side validation to check for HTML content before updating the profile.
   - Ensure that the server-side script validates the content and rejects any updates that include HTML tags.

2. **Sanitizing User Input**:
   - Sanitize user input to remove any HTML tags or scripts.
   - Use libraries or functions that can strip out HTML tags and prevent XSS attacks.

3. **Content Security Policy (CSP)**:
   - Implement a Content Security Policy (CSP) to restrict the sources from which scripts can be loaded.
   - This policy can help prevent the execution of inline scripts and other potentially dangerous content.

4. **Regular Expression Checks**:
   - Use regular expressions to detect and block HTML tags in the user input.
   - Regular expressions can be used to identify patterns that match HTML tags and scripts.

5. **Input Length Limits**:
   - Set limits on the length of the "about me" section to prevent overly long inputs that might contain hidden scripts.
   - This can help reduce the risk of XSS attacks by limiting the amount of data that can be injected.