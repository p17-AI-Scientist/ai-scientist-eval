```markdown
The administrators must enforce the “no HTML” policy on the server, because the client-side check can always be bypassed by the user.

Concretely, the server should:

1. **Validate the submitted *about me* text server-side.** For every update request, independently determine whether the content contains HTML. Since lessfriendly.com does not allow HTML, the server should reject any input containing HTML markup, using an allowlist approach: accept only the characters and constructs that are explicitly permitted (for example, plain text and line breaks), and reject everything else.

2. **Store the validated content as plain text.** The server must not rely on the browser’s check, and it must not store unvalidated input.

3. **HTML-encode the content when rendering it.** Even if validation is imperfect, the page that displays the profile must escape the stored text so that characters such as `<`, `>`, `&`, `"`, and `'` are rendered as text and cannot become HTML tags. This is most safely done by using a templating engine with automatic contextual escaping.

4. **Use defense in depth.** A Content Security Policy (CSP) that disallows inline scripts and restricts script sources can reduce the impact of any remaining injection, but CSP is not a substitute for server-side validation and output encoding.

The essential point is that the client-side script is only a convenience for honest users; the security decision must be made and enforced by the server, which is the only component the attacker does not control.
```
