# Answer to Question C.2: Preventing HTML Inclusion

The administrators of lessfriendly.com can prevent Eve from including HTML content in her profile using the following methods:

1. **Server-Side Validation**:
   - Implement server-side validation to check for HTML content before saving the "about me" section.
   - This ensures that even if Eve bypasses the client-side script, no HTML content is saved.

2. **Sanitizing User Input**:
   - Sanitize user input to remove any HTML tags or scripts before saving the content to the database.
   - Use libraries or functions that can effectively sanitize the input and prevent XSS attacks.

3. **Content Security Policy (CSP)**:
   - Implement a Content Security Policy (CSP) to restrict the sources from which scripts and other resources can be loaded.
   - This policy can prevent the execution of inline scripts and other potentially malicious content.

4. **Disabling JavaScript for Profile Editing**:
   - Disable JavaScript specifically for the profile editing page to prevent any client-side manipulation.
   - This ensures that the client-side script checking for HTML content cannot be bypassed.

5. **Regular Security Audits**:
   - Conduct regular security audits to identify and fix vulnerabilities in the website.
   - Use automated tools and manual reviews to ensure that the website is secure against XSS and other attacks.