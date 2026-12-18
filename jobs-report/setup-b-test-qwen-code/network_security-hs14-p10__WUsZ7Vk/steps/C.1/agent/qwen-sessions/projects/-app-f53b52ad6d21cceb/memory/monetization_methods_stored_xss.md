---
name: Monetization methods for stored XSS
description: Eve can earn money from the stored XSS vulnerability by stealing credentials, generating ad revenue, click‑jacking, affiliate commissions, extortion, or selling the exploit.
type: project
category: common_pitfall
keywords:
  - "XSS credential theft"
  - "ad impression clickjacking"
  - "affiliate referral fraud"
  - "ransom extortion via data leak"
  - "selling XSS exploit"
  - "evil.com payload"
usage_scenarios:
  - "Plan revenue streams from a web XSS bug"
  - "Assess financial impact of a stored XSS"
---
Eve can monetize the ability to embed arbitrary HTML/JavaScript in her profile in several ways:

1. **Credential theft** – Extend the script to send `document.cookie` (session cookie) to her server and sell the cookies on underground markets or use them to impersonate victims.
2. **Ad revenue** – Insert a hidden iframe or image that loads an advertisement network URL, generating impressions or pay‑per‑click revenue for Eve.
3. **Click‑jacking** – Overlay a transparent element that causes victims to click on paid ads, yielding per‑click payouts.
4. **Affiliate/referral fraud** – Load a resource from an affiliate link; each request credits Eve with a lead or sale.
5. **Ransom/extortion** – Collect usernames, emails, or other data and threaten public disclosure unless a ransom is paid.
6. **Exploit‑as‑a‑service** – Package the XSS payload and sell it to other attackers for a fee.

**Why:** The site does not sanitise the *about‑me* field and allows same‑origin script execution, giving Eve a covert channel to exfiltrate data and trigger outbound requests without user interaction.

**How to apply:** Deploy strict HTML sanitisation, Content‑Security‑Policy (no inline scripts, restrict external domains), and set session cookies with the `HttpOnly` flag to block `document.cookie` leakage. Monitor outbound traffic for anomalous external requests.
