## Answer C.2: Preventing HTML Injection

The administrators of lessfriendly.com can prevent Eve from including HTML content in her profile by implementing server-side validation in addition to the client-side script. Here are a few methods they could use to prevent HTML injection:

1. **Server-Side Validation**: The administrators can implement server-side validation to check for HTML content before saving the profile. This ensures that even if Eve bypasses the client-side script, the server will still validate the content and reject any HTML content.

2. **Sanitize Input**: The administrators can sanitize the input from the user before saving it to the database. This involves removing or escaping any HTML tags or special characters that could be used to inject HTML content. For example, they can use a library such as DOMPurify to sanitize the input and remove any potentially dangerous content.

3. **Content Security Policy (CSP)**: The administrators can implement a Content Security Policy (CSP) to restrict the sources of content that can be loaded on the page. This can prevent Eve from loading external resources or executing scripts that could be used to inject HTML content.

4. **Output Encoding**: The administrators can encode the output when displaying the profile content. This involves converting any special characters or HTML tags to their corresponding HTML entities, which are then rendered as text rather than being interpreted as HTML.

5. **Regular Expression Matching**: The administrators can use regular expressions to match and remove any HTML tags or attributes from the input. This can be done on both the client-side and server-side to ensure that any HTML content is removed before it is saved or displayed.

By implementing these methods, the administrators can prevent Eve from including HTML content in her profile and protect the website from XSS attacks.