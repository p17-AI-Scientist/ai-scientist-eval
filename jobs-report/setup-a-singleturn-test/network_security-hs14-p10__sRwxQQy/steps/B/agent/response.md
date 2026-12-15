

## Question B: Monetizing the Vulnerability

The vulnerability described is a **Stored Cross-Site Scripting (XSS)** flaw. By injecting malicious HTML/JavaScript into her "about me" section, Eve ensures that any visitor to her profile executes this script within the same-origin security context of `friendly.com`. This grants the script full access to the victim's authenticated session, cookies, local storage, and the ability to make authenticated API calls to the social network.

Eve can monetize this vulnerability through several rigorous methods:

1. **Session Hijacking and Account Trafficking**
   - **Mechanism & Reasoning:** The malicious script can read the victim's session cookies using `document.cookie`. Eve can then exfiltrate these tokens to an attacker-controlled server (e.g., `attacker.com`) via a hidden image request or `fetch()` API. Because the script runs in the victim's authenticated context, the stolen session bypasses `friendly.com`'s login mechanisms, granting Eve full control over the victim's account.
   - **Monetization:** Compromised social accounts often contain verified payment methods, private data, or influence. Eve can sell these high-value accounts on underground marketplaces. She can also use the hijacked accounts to conduct targeted scams against the victim's friend network, generating direct financial fraud.

2. **Click Fraud / Ad Revenue Abuse**
   - **Mechanism & Reasoning:** The script can programmatically interact with advertisements embedded on `friendly.com`. By simulating DOM events to click on ad banners or rapidly reloading ad iframes, the script triggers impression and click events without user interaction.
   - **Monetization:** If Eve is affiliated with an ad network or distributes the malicious profile to a large audience, she can generate massive volumes of illegitimate clicks. Advertisers pay on a cost-per-click (CPC) or cost-per-impression (CPM) basis, allowing Eve to extract revenue from the ad network fraudulently.

3. **Browser-Based Cryptomining**
   - **Mechanism & Reasoning:** The script can execute a CPU-intensive JavaScript algorithm, such as a proof-of-work hash function, running continuously in the victim's browser background.
   - **Monetization:** The victim's hardware is co-opted to mine cryptocurrencies (e.g., Monero) without their knowledge. The mined coins are automatically routed to a cryptocurrency wallet controlled by Eve. This provides a passive, continuous income stream that scales linearly with the number of profile visitors and their hardware capabilities.

4. **Credential Phishing and Data Harvesting**
   - **Mechanism & Reasoning:** The script can dynamically inject a transparent overlay containing a fake login form, or redirect the user to a malicious domain (`evil.com`) that perfectly mimics `friendly.com`. When the victim attempts to log in or interacts with the overlay, their credentials (username, password, and potentially 2FA tokens) are captured and sent to Eve's server.
   - **Monetization:** Stolen credentials have direct market value on dark web forums. Furthermore, Eve can use these credentials for credential stuffing attacks against other services. If users reuse passwords, Eve gains access to email, banking, or other financial accounts, which can be monetized through identity theft, unauthorized transactions, or blackmail.

In all cases, the financial exploit relies on leveraging the browser's same-origin policy, which treats the malicious script as a trusted part of `friendly.com`. This allows Eve to bypass frontend security controls and commodify the victim's session, hardware, or attention for direct monetary gain.