

### Answer to Question B

Eve can monetize the Stored XSS vulnerability by exploiting the fact that her injected script executes within the victim's browser context, effectively giving her access to the victim's session and browser capabilities.

Here are the primary methods Eve can use to make money:

**1. Session Hijacking and Identity Theft**
*   **Reasoning**: The malicious script runs with the same privileges as legitimate scripts on `friendly.com`. It has access to the Document Object Model (DOM) and can read session cookies (unless `HttpOnly` is strictly enforced).
*   **Action**: Eve injects a script that exfiltrates the victim's session token to a server she controls. To avoid detection, she can subsequently redirect the victim to `friendly.com/logout`, invalidating the session so the victim logs out and believes their account is secure.
*   **Monetization**: Eve can replay the stolen cookie to impersonate the victim. She can then access saved payment information, make fraudulent purchases, or sell the compromised account on the black market.

**2. Redirect Fraud and Ad Revenue**
*   **Reasoning**: The script controls the victim's browser navigation (`window.location`) or can create hidden iframes.
*   **Action**: Eve can script the browser to automatically redirect the visitor to a webpage she owns or controls.
*   **Monetization**: Eve can host the destination page on an ad-supported network (e.g., Google AdSense). She earns revenue for every impression (CPM) or click (CPC) generated. Since the traffic originates from a trusted social network profile (Eve's), the likelihood of user interaction is higher than with standard ads.

**3. Phishing and Credential Harvesting**
*   **Reasoning**: The malicious code runs on the `friendly.com` domain, so the browser's address bar remains `friendly.com`. This maintains the victim's trust in the interface's legitimacy.
*   **Action**: Eve uses DOM manipulation (e.g., `document.write` or CSS overlays) to display a fake login prompt, a "Verify your account" modal, or a "Claim Prize" form over the actual content.
*   **Monetization**: When the victim enters their credentials, Eve captures them. These credentials can be sold to other attackers or used for "credential stuffing" attacks against other platforms where users reuse passwords.

**4. Client-Side Cryptomining**
*   **Reasoning**: The script executes on the victim's machine, utilizing their CPU/GPU cycles.
*   **Action**: Eve can embed a JavaScript-based cryptocurrency miner (e.g., for Monero) into her "about me" section.
*   **Monetization**: As users visit Eve's profile, their computers silently mine cryptocurrency for Eve's wallet. This generates passive income for Eve at the expense of the visitors' hardware resources.

**5. Spam and Social Engineering**
*   **Reasoning**: The script has access to the page's DOM, which may contain the list of the victim's friends or contacts.
*   **Action**: The script can automatically iterate through the victim's friend list and send direct messages or posts containing a link to a malicious site or a request for money (e.g., "I'm in trouble, please send funds to this wallet address").
*   **Monetization**: Friends may send money out of concern or click the link, which could lead to further exploitation or direct payment to Eve.