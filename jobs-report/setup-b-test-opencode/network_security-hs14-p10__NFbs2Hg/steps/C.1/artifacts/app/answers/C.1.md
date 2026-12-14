# Answer to Question C.1: Blocking HTML

Eve can include HTML content in her profile on lessfriendly.com despite the client-side script that checks for HTML content using the following methods:

1. **Disabling JavaScript**:
   - Eve can disable JavaScript in her browser before editing her profile.
   - This prevents the client-side script from running and checking for HTML content.
   - Eve can then include HTML content in her "about me" section and submit it without any validation.

2. **Modifying the Client-Side Script**:
   - Eve can inspect the client-side script using her browser's developer tools.
   - She can modify the script to bypass the HTML content check.
   - For example, she can change the condition that checks for HTML tags to always return false.

3. **Using URL Encoding**:
   - Eve can encode the HTML content using URL encoding.
   - The client-side script may not recognize the encoded HTML as such.
   - The server-side script, if not properly configured, may decode the content and render it as HTML.

4. **Using Event Handlers**:
   - Eve can include HTML content within event handlers such as `onclick`, `onmouseover`, etc.
   - The client-side script may not check for HTML content within these attributes.
   - When the event is triggered, the HTML content is executed.

5. **Using CSS and JavaScript in Other Attributes**:
   - Eve can include HTML content in other attributes such as `style`, `href`, `src`, etc.
   - The client-side script may not check for HTML content in these attributes.
   - The content is executed when the attribute is processed.