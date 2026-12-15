We need to answer question C.1: "Describe one possible attack when you type https://www.x.com versus typing http://www.x.com? Is there any difference? Explain."

Explain the difference: When typing https directly, you bypass the HTTP redirect, so attacker could perform a DNS hijack or man-in-the-middle, leading to TLS stripping? Actually if you type https directly, the browser will attempt TLS handshake; if attacker can block DNS or modify to point to malicious site with no valid cert, you may see warning or possible SSL stripping but you might get warning. If you type http, the site redirects to https; attacker can perform a malicious redirect (e.g., intercept HTTP request and serve a phishing page or TLS stripping via HTTPS downgrade). Also can perform a "SSL stripping" attack: attacker intercepts HTTP request and provides an HTTP version of the site, preventing the redirect, perhaps using HSTS preload? Without HSTS, initial http is vulnerable.

Thus answer: Attack is SSL stripping / downgrade attack. If user types http, attacker can intercept and serve a bogus page, or modify redirect to malicious site, stealing credentials. If user types https directly, attacker cannot easily downgrade because the client will attempt TLS and will see certificate warnings if certificate is invalid. However, still vulnerable to DNS hijacking (point to malicious server) and then MITM with fraudulent cert (if attacker has compromised CA or uses self-signed and user ignores warnings). So difference: using http first gives extra opportunity for attacker to intervene before encryption.

Provide rigorous reasoning.

We must output in markdown file at path /app/answers/C.1.md. So just the content of the answer.

Thus produce markdown with heading maybe.

Let's write:

**Answer** etc.

We'll describe attack: SSL stripping via HTTP request, difference etc.

Ok.