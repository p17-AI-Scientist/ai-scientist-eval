The task: produce a markdown answer to question A: Privacy Violation (2 points). Must explain how Eve can discover usernames of visitors to her profile using XSS, given that the username is displayed on page for logged-in user. She can inject HTML in about me. So she can embed JS that reads the displayed username from DOM and exfiltrates it (e.g., via image request to Eve's server). Also can use CSRF to get logout etc. But only need to explain how to discover usernames. Provide reasoning.

We must output the content of /app/answers/A.md exactly. So produce markdown with answer. Provide rigorous reasoning.

Let's craft:

- Since site does not sanitize about me, Eve can inject script tag.
- When another user visits her profile, page includes script executed in context of that user's session (same origin). So script can read document to locate username element (e.g., id="username").
- Then script can send data to Eve's server via GET request (image beacon, fetch, etc.) which includes username as parameter. Because request is same-origin? Actually cross-origin image request allowed, no CORS needed.
- Eve collects usernames.

Add step-by-step and note that attacker does not need to know who visited; script runs only for visitors.

Explain why it violates privacy: user IDs leaked.

Add potential code snippet.

Provide rigorous reasoning.

Make answer in markdown.

Let's produce.