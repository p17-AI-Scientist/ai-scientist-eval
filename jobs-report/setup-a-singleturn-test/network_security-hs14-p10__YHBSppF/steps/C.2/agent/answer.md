To prevent Eve from including HTML content in her profile on lessfriendly.com, the administrators should implement the following measures:

1. **Server-Side Validation**: While client-side checks can provide immediate feedback, they can be bypassed by determined attackers. Therefore, server-side validation is crucial. The server should validate the input to ensure it does not contain any HTML tags or scripts. This can be done by:
   - Using regular expressions to detect and block HTML tags.
   - Using a library or framework that automatically sanitizes input data.

2. **Content Security Policy (CSP)**: Implement a strong Content Security Policy to mitigate the risks of any remaining XSS vulnerabilities. CSP is an added layer of security that helps detect and mitigate certain types of attacks, including XSS. It allows you to specify the domains that the browser should consider as valid sources of executable scripts.

3. **Output Encoding**: Ensure that any user-generated content is properly encoded before being displayed on the page. This can prevent the browser from interpreting the content as HTML or JavaScript.

4. **Regular Audits and Updates**: Regularly audit the website for vulnerabilities and keep all software, including the web server, database, and any libraries or frameworks, up to date with the latest security patches.

By implementing these measures, the administrators can significantly reduce the risk of Eve or any other malicious user including HTML content in their profiles.
