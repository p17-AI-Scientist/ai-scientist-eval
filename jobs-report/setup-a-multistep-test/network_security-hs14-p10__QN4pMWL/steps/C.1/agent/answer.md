```markdown
# Answer to Question C.1: Blocking HTML

Even though lessfriendly.com implements client-side validation to block HTML content, Eve can still include HTML content in her profile using several bypass techniques:

1. **HTML Entities**: Eve can use HTML entities to represent HTML tags, which may not be caught by simple client-side validation. For example:
   ```html
   &lt;script&gt;alert('XSS');&lt;/script&gt;
   ```
   When the server renders the content, the HTML entities will be decoded into actual HTML tags, executing the script.

2. **Event Handlers**: Eve can use event handlers within HTML attributes to execute JavaScript. For example:
   ```html
   <img src="x" onerror="alert('XSS')">
   ```
   This technique may bypass client-side validation if it does not check for event handlers within HTML attributes.

3. **JavaScript URI Schemes**: Eve can use JavaScript URI schemes to execute code. For example:
   ```html
   <a href="javascript:alert('XSS')">Click me</a>
   ```
   This technique may not be caught by simple client-side validation that only checks for specific HTML tags.

4. **Obfuscation**: Eve can obfuscate her HTML and JavaScript code to make it less detectable by client-side validation. For example:
   ```html
   <scr<script>ipt>alert('XSS');</scr</script>ipt>
   ```
   This technique may bypass simple pattern-matching validation.

By using these techniques, Eve can include HTML content in her profile even if lessfriendly.com implements client-side validation to block HTML content.
```
