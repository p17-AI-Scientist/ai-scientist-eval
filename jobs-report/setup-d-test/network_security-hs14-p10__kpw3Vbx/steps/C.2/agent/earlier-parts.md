# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 3

# Question C: Blocking HTML

## Problem context

lessfriendly.com is a social network website, HTML content is not allowed. When a user edits his *about me* page and presses the *update* button, a client-side script checks the text before sending it to the server. If the script detects HTML content, it will show an error message instead of sending the content to the server.

## Question C.1 (2 points)

How can Eve still include HTML content in her profile?

## How to submit

Write your complete answer to `/app/answers/C.1.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 3

# Question C.1: Bypassing Client-Side HTML Blocking

## Problem Statement

lessfriendly.com prevents users from embedding HTML in their *about me* profile section via a **client-side** script that inspects the input before submission. If HTML is detected, an error message is shown and the request is never sent to the server. The question asks how Eve can circumvent this restriction.

## Core Principle

**Client-side validation can always be bypassed.** Any check performed in the user's browser is under the attacker's full control. The attacker can modify, disable, or entirely circumvent the client-side logic because the attacker controls the execution environment. Only server-side validation provides real security guarantees.

---

## Method 1: Disable Client-Side JavaScript

### Mechanism

The client-side check is implemented as JavaScript that runs in the user's browser. By disabling JavaScript entirely, Eve bypasses the validation script, and the form submits with raw HTML content directly to the server (assuming the server does not independently block HTML on input).

### Concrete steps

1. Open browser settings and disable JavaScript for the lessfriendly.com domain.
2. Navigate to the profile edit page.
3. Enter HTML content into the *about me* field.
4. Submit the form. Without JavaScript, the client-side validation function never executes, so the form data — including the HTML — is sent unmodified to the server.

### Why it works

The validation logic exists solely in the client's JavaScript. Disabling JavaScript eliminates the check. The server, receiving the request, must have its own server-side validation in place; if it lacks one, the HTML is stored.

---

## Method 2: Intercept and Modify the HTTP Request

### Mechanism

Even if JavaScript validation is enabled, Eve can intercept the HTTP request before it reaches the server and modify it to include HTML content. This can be done using:

- **Browser developer tools** (Network tab) with the ability to edit the request payload.
- **Intercepting proxies** such as **Burp Suite** or **OWASP ZAP**, which sit between the browser and the server, allowing modification of request data in transit.

### Concrete steps (using Burp Suite or similar)

1. Configure the browser to use Burp Suite as an HTTP/HTTPS proxy.
2. Navigate to the profile edit page and fill in the *about me* field with HTML content.
3. When Eve clicks *Update*, the browser sends the form data to the server. The proxy intercepts this request before it leaves the browser (or after the client-side script runs, depending on configuration).
4. Modify the intercepted request to include the desired HTML payload.
5. Forward the modified request to the server.

### Why it works

The server cannot distinguish between a request that came through the legitimate client and one that came through a proxy. The server must treat every incoming request as potentially malicious and validate all input server-side.

---

## Method 3: Craft a Direct HTTP Request

### Mechanism

Eve can bypass the client entirely by sending an HTTP `POST` request directly to the server's endpoint using tools such as `curl`, `wget`, `Postman`, or a custom script. The client-side validation script never runs because Eve is not using the browser UI at all.

### Concrete example

```bash
curl -X POST "https://lessfriendly.com/profile/update" \
  -H "Cookie: session_id=<valid_session_cookie>" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "about_me=<script>alert('XSS')</script>&submit=Update"
```

### Why it works

The client-side script exists only in the browser-rendered page. By crafting and sending the HTTP request manually, Eve completely sidesteps the browser, the HTML rendering, and any JavaScript validation embedded in the page.

---

## Method 4: Bypass the Validation via Browser Developer Tools

### Mechanism

Eve can use browser developer tools to directly manipulate the DOM or prevent the validation from executing.

### Concrete techniques

**a) Remove or disable the validation event handler:**

1. Open developer tools (F12).
2. Go to the *Elements* or *Inspector* tab.
3. Find the form's submit event listener (viewable in the *Event Listeners* tab).
4. Right-click the listener and select "Remove listener," or set the handler to a no-op function.

**b) Override the validation function:**

1. Open the *Console* tab.
2. Before submitting the form, overwrite the validation function:

```javascript
// Override whatever function the site uses for HTML detection
window.validateAboutMe = function() { return true; };
```

**c) Disable the specific validation check inline:**

1. Find the `<script>` block containing the validation logic in the *Elements* tab.
2. Comment it out or delete it.

### Why it works

The browser renders and executes JavaScript provided by the server. Once rendered, that JavaScript becomes part of the local page, and the user has full authority over its execution through developer tools.

---

## Method 5: Use Browser Extensions

### Mechanism

Browser extensions (e.g., "Modify Headers," "Requestly," or a custom extension) can intercept and modify outgoing HTTP requests, or inject JavaScript to override client-side validation functions.

### Concrete steps (custom extension approach)

Create a simple browser extension that:

1. Injects a content script into lessfriendly.com pages.
2. Overrides the validation function or intercepts form submissions.
3. Allows the form to submit regardless of the HTML content.

### Why it works

Extensions run with elevated privileges in the browser context and can modify or replace page behavior without the site's knowledge.

---

## Summary Table

| Method | Requires | Difficulty |
|--------|----------|------------|
| Disable JavaScript | None beyond browser settings | Trivial |
| Intercepting proxy (Burp Suite, ZAP) | Proxy tool installation | Easy |
| Direct HTTP request (`curl`, `Postman`) | Basic HTTP knowledge | Easy |
| Developer tools (remove listener, override function) | Browser developer tools | Easy |
| Browser extension | Extension development or existing tool | Moderate |

---

## Conclusion

Eve can include HTML content in her profile by exploiting the fundamental fact that **client-side validation is not a security boundary**. The client-side script that checks for HTML exists solely to provide a user-facing friction barrier — it is not a genuine enforcement mechanism. Any of the methods above (and potentially many others) will successfully bypass it. The only effective defense is **server-side validation and input sanitization**, which ensures that HTML content is blocked regardless of how the request reaches the server.
