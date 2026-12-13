```markdown
# Answer to Question C.2: Preventing HTML Inclusion

To prevent Eve from including HTML content in her profile, the administrators of lessfriendly.com should implement the following measures:

1. **Server-Side Validation**: In addition to client-side validation, implement server-side validation to check for HTML content. Server-side validation is more secure because it cannot be bypassed by manipulating the client-side code.

2. **Input Sanitization**: Sanitize user input to remove or escape any HTML tags and attributes. This can be done using libraries or functions specifically designed for input sanitization, such as DOMPurify or the `htmlspecialchars` function in PHP.

3. **Content Security Policy (CSP)**: Implement a Content Security Policy (CSP) to restrict the sources from which scripts can be loaded and executed. A well-configures CSP can prevent the execution of inline scripts and scripts from unauthorized sources.

4. **Output Encoding**: Encode user-generated content before rendering it on the page. This ensures that any HTML or JavaScript code included in the content is treated as text and not executed as code.

By implementing these measures, the administrators of lessfriendly.com can effectively prevent Eve from including HTML content in her profile.
```
