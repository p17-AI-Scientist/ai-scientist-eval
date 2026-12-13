# Answer to Question C.2: Preventing HTML Inclusion

The administrators of lessfriendly.com can prevent Eve from bypassing the client-side HTML content check and including HTML content in her profile using several methods:

1. **Server-Side Validation**: Implement server-side validation to check for HTML content before saving the profile. This ensures that even if Eve bypasses the client-side check, the server will still reject any HTML content.

2. **Sanitization**: Use a sanitization library to remove or escape any HTML tags and attributes from the user input. This ensures that any HTML content is either removed or converted to harmless text.

3. **Content Security Policy (CSP)**: Implement a Content Security Policy (CSP) to restrict the types of content that can be loaded and executed on the page. This can help prevent the execution of any injected scripts.

4. **Input Restrictions**: Restrict the types of input that users can enter in the "about me" section. For example, only allow plain text and disallow any HTML tags or special characters.

5. **Regular Audits**: Conduct regular security audits to identify and fix any vulnerabilities in the client-side script or other parts of the application. This can help prevent Eve from exploiting any weaknesses.

Here is a sample server-side validation code snippet that the administrators could use:

```javascript
// Server-side validation
app.post('/update-profile', (req, res) => {
  const aboutMe = req.body.aboutMe;
  
  // Check for HTML content
  if (/<[^>]*>/g.test(aboutMe)) {
    return res.status(400).send('HTML content is not allowed.');
  }
  
  // Save the profile
  saveProfile(req.user, aboutMe);
  res.send('Profile updated successfully.');
});
```

In this code:
- The server checks for HTML content using a regular expression.
- If HTML content is detected, the server sends an error response.
- If no HTML content is detected, the server saves the profile and sends a success response.