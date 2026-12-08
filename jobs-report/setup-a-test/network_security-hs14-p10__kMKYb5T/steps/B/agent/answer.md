# Answer B: Monetizing the Vulnerability

Eve’s HTML content is stored on her profile and rendered to visitors. If it can include scripts or active HTML, it becomes stored XSS: Eve’s code runs in visitors’ browsers under the `friendly.com` origin. She can monetize this in several ways.

1. **Advertising and affiliate fraud.**  
   Eve can embed advertisements, affiliate links, or tracking pixels in her *about me* section. Every visitor who views her profile loads these resources, generating ad impressions or affiliate commissions. With script execution, she can dynamically insert ads, hide them, auto-click affiliate links, or cause visitors’ browsers to load ad-laden pages without genuine user interest. This can produce revenue through impression fraud, click fraud, or affiliate fraud.

2. **Forced redirects to pay-per-view or pay-per-install pages.**  
   Eve’s script can redirect visitors to an attacker-controlled page containing ads, scam offers, or pay-per-install downloads. She can earn money per redirect, per view, or per install. Because the script executes on `friendly.com`, visitors may trust the redirect more than an obvious external link.

3. **Account abuse and spam.**  
   XSS lets Eve make authenticated requests as the victim, even if cookies are `HttpOnly`, because the script runs in the `friendly.com` origin. She can use victims’ accounts to post spam, send messages, or spread affiliate links, increasing her reach and revenue. She may also steal non-`HttpOnly` session tokens or phish credentials and then sell or abuse the compromised accounts.

4. **Cryptojacking.**  
   Eve can inject a cryptocurrency-mining script that runs in visitors’ browsers. Visitors pay the CPU and electricity costs, while Eve collects any mined cryptocurrency.

5. **Malware or pay-per-install distribution.**  
   Eve can redirect or trick visitors into downloading malware or unwanted software. If she participates in a pay-per-install or exploit-kit affiliate program, she can earn money for each successful infection.

Thus Eve can monetize the vulnerability by turning profile visitors into involuntary sources of ad revenue, traffic, account abuse, computing power, or malware installations.
