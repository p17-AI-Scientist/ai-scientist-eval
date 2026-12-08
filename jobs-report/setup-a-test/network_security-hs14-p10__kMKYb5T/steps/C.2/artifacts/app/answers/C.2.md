# Answer C.2: Preventing HTML Injection Server-Side

The administrators must enforce the “no HTML” policy on the **server**, because the client-side check is under the user’s control and can always be bypassed.

Recommended measures:

1. **Validate on the server before storing.**  
   When the update request reaches the server, the server must independently check the *about me* field. Since HTML is not allowed, the server should reject any request whose field contains HTML markup, returning an error and not storing the content. The check must not rely on the browser’s JavaScript.

2. **Use a robust HTML parser, not regular expressions.**  
   The server should parse the submitted text with a well-tested HTML parser or sanitizer and reject or remove all tags and attributes. Simple regex checks are error-prone and can be bypassed with malformed or obfuscated markup.

3. **Encode on output as a second layer.**  
   Even if stored data is later found to contain markup, the server should HTML-encode the *about me* field when rendering it, so that `<` becomes `&lt;`, `>` becomes `&gt;`, quotes are encoded, etc. This makes the content display as plain text rather than being interpreted as HTML.

4. **Defense in depth with CSP.**  
   A strict Content Security Policy can reduce the impact of any missed injection by disallowing inline scripts and restricting script sources. CSP is not a substitute for server-side validation and output encoding, but it is a useful additional control.

Thus the administrators prevent Eve from including HTML by rejecting or sanitizing HTML **on the server** and by output-encoding the stored text when displaying it. Client-side validation may remain as a usability feature, but it must not be the security boundary.
