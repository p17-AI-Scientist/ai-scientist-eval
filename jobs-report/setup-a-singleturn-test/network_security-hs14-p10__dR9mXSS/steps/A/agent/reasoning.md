We need to answer the exam question, providing rigorous reasoning and describing how Eve can discover usernames of visitors (privacy violation) using XSS in the about me section. Likely using JavaScript to read the username displayed in the corner (assuming it's in DOM) and exfiltrate it (e.g., via image request to Eve's server). Steps:

1. Insert script tag that runs when profile page loads.
2. Script reads the DOM element containing the logged-in user's username (e.g., element with id="username").
3. Sends it to attacker via a GET request to Eve's server (image beacon, fetch, XMLHttpRequest).
4. As each user visits, their username is sent, allowing Eve to learn who visited.

We can elaborate on the assumptions: that the site does not have CSP; that XSS is reflected/persistent; that same-origin policy does not block reading from same origin; script runs in context of friendly.com, thus can access DOM.

Also discuss possible mitigations: escaping, CSP, HttpOnly, not reflecting usernames in DOM, etc.

Write answer in Markdown.

Write as A.md content.

Let's produce thorough answer.

