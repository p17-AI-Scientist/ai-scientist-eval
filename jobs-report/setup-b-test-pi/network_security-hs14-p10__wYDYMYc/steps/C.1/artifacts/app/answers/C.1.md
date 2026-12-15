## Answer C.1: Bypassing Client-Side HTML Blocking

Eve can still include HTML content in her profile on lessfriendly.com despite the client-side script that checks for HTML content. Here are a few methods she could use to bypass this restriction:

1. **Disable JavaScript**: Eve can disable JavaScript in her browser before editing her profile. This will prevent the client-side script from running and checking for HTML content. She can then include HTML content in her profile and submit it without any validation.

2. **Modify the Client-Side Script**: Eve can modify the client-side script in her browser's developer tools to bypass the HTML check. She can comment out or remove the code that checks for HTML content, allowing her to submit HTML content without triggering the error message.

3. **Use Encoded HTML**: Eve can use encoded HTML entities to include HTML content in her profile. For example, she can use `&lt;script&gt;` instead of `<script>`. The client-side script may not detect encoded HTML entities as HTML content, allowing her to submit the encoded HTML, which will then be decoded and rendered by the browser.

4. **Use Event Handlers**: Eve can use event handlers such as `onclick`, `onload`, or `onmouseover` to include and execute JavaScript code. For example, she can include an image with an `onerror` event handler that executes a malicious script. The client-side script may not detect event handlers as HTML content, allowing her to submit the event handlers and execute the malicious script.

5. **Use CSS Expressions**: Eve can use CSS expressions to execute JavaScript code. For example, she can include a style attribute with a CSS expression that executes a malicious script. The client-side script may not detect CSS expressions as HTML content, allowing her to submit the CSS expressions and execute the malicious script.

Each of these methods exploits the limitations of the client-side script to bypass the HTML check and include HTML content in Eve's profile.