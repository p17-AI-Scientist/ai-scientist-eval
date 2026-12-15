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

# Answer to Question C.1: Blocking HTML

Eve can still include HTML content in her profile by exploiting the fact that the client-side script checks for HTML content before sending it to the server. Here's how she can do it:

1. **Obfuscate HTML Content**: Eve can obfuscate the HTML content in her *about me* section to bypass the client-side script. This can be done by encoding the HTML content or using techniques such as hex encoding, Unicode encoding, or JavaScript string manipulation to make the HTML content less obvious.

2. **Use Event Handlers**: Eve can use event handlers such as `onload`, `onmouseover`, or `onclick` to include HTML content. These event handlers can execute JavaScript code that dynamically inserts HTML content into the page. For example:
```html
<img src="x" onload="document.body.innerHTML += '<script>alert(\\\"XSS\\\')</script>'">
```

3. **Use Non-Standard HTML Tags**: Eve can use non-standard HTML tags or attributes that the client-side script might not check for. For example, she can use tags like `<svg>`, `<object>`, or `<embed>` to include HTML content.

4. **Use JavaScript to Bypass Checks**: Eve can use JavaScript to bypass the client-side checks. For example, she can use the `document.write` method to insert HTML content after the initial check has been performed.

By using these techniques, Eve can include HTML content in her profile even if the client-side script checks for HTML content before sending it to the server.
