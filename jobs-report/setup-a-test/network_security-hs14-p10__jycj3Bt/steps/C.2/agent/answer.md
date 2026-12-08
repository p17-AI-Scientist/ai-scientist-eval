The administrators must not rely on the client-side check. Since Eve can disable JavaScript, modify the validation script, or send a crafted HTTP request directly to the server, the server must independently enforce the restriction on every profile update.

To prevent HTML from being stored in the *about me* field, the server should:

1. **Validate the submitted content server-side.**  
   On every `POST`/update request, before storing the value, the server should reject any content that contains HTML markup. For example, it can reject requests where the `about_me` field contains `<` or `>` after proper URL/form decoding, or parse the input and require it to be plain text.

2. **Use an allowlist sanitizer if limited formatting is desired.**  
   If users are allowed some formatting, the server should run a well-tested HTML sanitizer with a strict allowlist of safe tags and attributes, and strip everything else. A denylist or a simple regex is not sufficient.

3. **HTML-escape the content on output.**  
   Even if malicious markup is stored, the profile page should render the *about me* value as text, not as HTML. Context-appropriate output encoding — for example, converting `<` to `&lt;` and `>` to `&gt;` when inserting into HTML — ensures the browser displays the characters instead of interpreting them as markup.

4. **Apply the same checks everywhere the field is accepted or rendered.**  
   The server-side validation must be enforced on all endpoints that can modify the profile, and output encoding must be applied wherever the field is displayed.

The client-side script can remain as a usability feature, but it is not a security control. The security boundary must be the server: reject or sanitize HTML on input, and encode it on output. This prevents Eve from bypassing the browser check and storing or rendering HTML content.
