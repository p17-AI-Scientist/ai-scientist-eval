We need to answer question C.2: How can administrators prevent that? So they'd prevent client-side script bypass, i.e., enforce server-side sanitization/validation, Content security policy, etc. Provide rigorous reasoning.

We need to produce Markdown file with answer. Probably short but rigorous.

Let's craft answer: They should validate input on server, not rely on client-side checks, use whitelist sanitization, encode output (HTML-escape), use CSP to block script injection, set content-type, same-site cookies. They could also implement a Content Security Policy disallowing inline scripts, use X-XSS-Protection, etc. Provide reasoning: client can modify or disable JS, must server enforce.

Write answer.

