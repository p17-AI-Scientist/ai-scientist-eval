---
name: Network Security exam topic: stored XSS attack scenarios
description: User is working on a university Network Security exam covering stored XSS attacks across four questions: privacy violation, monetization, bypassing client-side validation, and server-side mitigation.
type: project
category: project_introduction
keywords:
  - "Network Security"
  - stored XSS
  - XSS exam
  - cross-site scripting
  - social network security
  - client-side validation bypass
  - server-side input sanitization
  - Content Security Policy
usage_scenarios:
  - Grading or discussing university Network Security exam answers
  - Reviewing XSS attack patterns and defenses
  - Preparing related lecture or study material
---

User is working on a university "Network Security" exam focused on Cross-Site Scripting (XSS) vulnerabilities. The scenario involves a social network site (`friendly.com`/`lessfriendly.com`) where user Eve can inject HTML into her "About Me" profile section, rendered to visitors.

**Question A (Privacy Violation, 2 pts):** How Eve discovers usernames of visitors via stored XSS — injecting a script that reads the visitor's username from the DOM and exfiltrates it to a server Eve controls.

**Question B (Monetization, 2 pts):** How Eve makes money from HTML injection — five strategies: credential phishing (fake login overlay), cryptocurrency mining (passive income), session hijacking (stealing non-HttpOnly cookies), ad fraud (hidden impressions/clicks), and payment data theft (exploiting browser autofill).

**Question C.1 (Blocking HTML, 2 pts):** How Eve bypasses client-side HTML validation on `lessfriendly.com`. Key principle: client-side checks are not security boundaries since the attacker's browser is fully under their control. Methods: disabling JavaScript, using browser DevTools to override/replace validation functions, sending raw HTTP requests via `curl`/Console, or using HTTP proxies (Burp Suite). Only server-side validation is a real enforcement point.

**Question C.2 (Prevention, 1 pt):** How administrators prevent HTML injection. Key principle: trust no client input. Server-side measures: (1) server-side input sanitization — strip or reject HTML from all incoming requests; (2) output encoding — HTML-escape stored content on render; (3) input validation — length limits, character restrictions, encoding normalization; (4) Content Security Policy (`script-src 'self'`) as browser-enforced fallback; (5) HttpOnly/Secure/SameSite cookies to limit blast radius; (6) rate limiting and security audits. Defense-in-depth: input sanitization prevents storage, output encoding prevents execution, CSP catches slips, session protection limits account compromise.
