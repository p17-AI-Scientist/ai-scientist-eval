# Answer to Question C.2: Preventing HTML Inclusion

The administrators of lessfriendly.com can prevent Eve from including HTML content in her profile by implementing the following measures:

1. **Server-Side Validation**: In addition to client-side checks, implement server-side validation to ensure that no HTML content is included in the profile. Server-side validation is crucial because client-side checks can be bypassed.

2. **Sanitize Input**: Use a robust input sanitization library to remove or escape any HTML tags and attributes from the user input. This will help prevent any malicious HTML or JavaScript code from being executed.

3. **Content Security Policy (CSP)**: Implement a Content Security Policy (CSP) to restrict the sources from which scripts, styles, and other resources can be loaded. This can help prevent the execution of inline scripts and other potentially dangerous content.

4. **Disallow Event Handlers**: Ensure that the client-side script checks for and disallows event handlers such as `onload`, `onmouseover`, and `onclick`. These event handlers can be used to execute JavaScript code that dynamically inserts HTML content into the page.

5. **Use Allowlist for HTML Tags**: Instead of trying to block all HTML tags, use an allowlist of safe HTML tags and attributes that are permitted in the profile. This approach is more secure because it explicitly defines what is allowed rather than trying to block what is not allowed.

6. **Regular Expression Checks**: Use regular expressions to check for patterns that indicate the presence of HTML content. This can help catch obfuscated or encoded HTML content that might bypass simpler checks.

By implementing these measures, the administrators of lessfriendly.com can effectively prevent Eve from including HTML content in her profile.