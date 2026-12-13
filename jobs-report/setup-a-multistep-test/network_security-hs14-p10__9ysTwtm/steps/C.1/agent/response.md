

`, the file contains `
`.
So I should output the raw markdown text.

I will output the text now.
I will ensure there are no leading/trailing spaces that might mess up the file.
I will start with "Eve can include..."
I will end with "...HTML content."
I will ensure newlines are correct.

One detail: "Write your complete answer to `/app/answers/C.1.md`".
This implies the file is `C.1.md`.
The content is the answer.
I will output the answer.
I will output the markdown.

I'm ready.
I will produce the response.
I will double check the question number.
"Question C.1".
Yes.

Final check of the text.
"Eve can include HTML content in her profile by bypassing the client-side validation..."
This is accurate.
I will output it.
I will use the structure derived above.
I will use bolding for key terms.
I will use lists.
I will use headers for methods.
This is the best format.

I will output the text now.
I will not add any conversational filler.
Just the answer.
The prompt says "You answer exam questions... Your reply is saved verbatim".
So I will output the exam answer.

One final check.
"Question C.1 (2 points)".
My answer is worth 2 points?
It covers the concept and 3 methods.
It's worth 2 points.
It's sufficient.
I will output.

Wait, should I put the title "Question C.1" at the top?
The prompt says "Write your complete answer to `/app/answers/C.1.md`".
If I put "Question C.1" at the top, the file will contain it.
Usually, exam answers start with the question number or just the answer.
Given the file is named `C.1.md`, the header `Question C.1` is redundant but okay.
I will omit the header to be safe and just provide the answer text.
The previous answers (A, B) didn't have headers in the model's response (based on my thought simulation).
I will follow that.
Start with the answer.

I will output the text.
I will use the text drafted above.
I will ensure the formatting is clean.
I will ensure the reasoning is clear.

I will output the text.
I will not use code blocks.
I will just type the markdown.

One last check.
Is "HTML content" specific?
Maybe she can include it via `<object>` or `<embed>`?
The script checks for "HTML content". It likely scans for `<`.
So `<object>` would also be caught.
So bypassing the script is the only way.
My answer covers this.
I will output.

Final text:
Eve can include HTML content in her profile by bypassing the client-side validation. The restriction is enforced by a script running in the user's browser. Since Eve controls her browser, she can prevent this script from executing or manipulating the request before it is sent to the server. The server, which appears to trust the client's submission, will then store the malicious content.

Eve can achieve this using the following methods:

### 1. Disabling JavaScript
The validation logic is a "client-side script." If Eve disables JavaScript in her browser (via settings or an extension), the script will not execute.
*   **Reasoning:** Web forms have a default behavior of submitting the content of input fields to the server via an HTTP POST request when the submit button is clicked. Without the JavaScript listener to intercept this event and validate the content, the browser will send the raw text field content (including HTML) to the server.

### 2. Network Interception
Eve can use a proxy tool (such as Burp Suite) or browser Developer Tools to intercept the HTTP request.
*   **Reasoning:** The security check happens locally. Eve can view the outgoing request structure and modify the payload to include the malicious HTML, or simply construct a custom request (using `curl` or a script) that targets the server endpoint directly, bypassing the client application's logic entirely.

### 3. DOM Manipulation
Eve can use the browser's developer console to tamper with the page's code before submitting the form.
*   **Reasoning:** The validation script is part of the Document Object Model (DOM). Eve can delete the script element or override the function responsible for checking the text (e.g., by modifying the function's return value to always be `true`).
*   **Execution:** After neutralizing the script in the console, Eve clicks "Update", and the browser submits the HTML payload to the server.

**Conclusion:**
The vulnerability stems from trusting client-side validation. Because Eve controls the execution environment, she can prevent the check from executing or bypass it at the network level, forcing the server to accept and store the HTML content.

This is the final text.
I will output it.
I will ensure no extra characters.
I will output the markdown.
I will not use code blocks.
I will just output the text.
The system will save it as `C.1.md`.
The content will be the answer.

I will output now.


Eve can include HTML content in her profile by **bypassing the client-side validation**. The restriction is enforced by a script running in the user's browser. Since Eve controls her browser, she can prevent this script from executing or manipulate the request before it is sent to the server. The server, which appears to trust the client's submission without independent validation, will then store the malicious content.

Eve can achieve this using the following methods:

### 1. Disabling JavaScript
The validation logic is a "client-side script." If Eve disables JavaScript in her browser (via settings or an extension like NoScript), the script will not execute.
*   **Reasoning:** Web forms have a default behavior of submitting the content of input fields to the server via an HTTP POST request when the submit button is clicked. Without the JavaScript listener to intercept this event and validate the content, the browser will send the raw text field content (including HTML) to the server.

### 2. Network Interception (Proxying)
Eve can use a proxy tool (such as Burp Suite) or browser Developer Tools to intercept the HTTP request.
*   **Reasoning:** The security check happens locally. Eve can view the outgoing request structure and modify the payload to include the malicious HTML, or simply construct a custom request (using `curl` or a script) that targets the server endpoint directly, bypassing the client application's logic entirely.

### 3. DOM Manipulation
Eve can use the browser's developer console to tamper with the page's code before submitting the form.
*   **Reasoning:** The validation script is part of the Document Object Model (DOM). Eve can delete the script element or override the function responsible for checking the text (e.g., by modifying the function's return value to always be `true`).
*   **Execution:** After neutralizing the script in the console, Eve clicks "Update", and the browser submits the HTML payload to the server.

**Conclusion:**
The vulnerability stems from trusting client-side validation. Because Eve controls the execution environment, she can prevent the check from executing or bypass it at the network level, forcing the server to accept and store the HTML content.