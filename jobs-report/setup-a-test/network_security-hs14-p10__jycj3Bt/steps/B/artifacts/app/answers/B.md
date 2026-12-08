Because the “about me” HTML is rendered by `friendly.com` to every visitor of Eve’s profile, Eve can treat her profile as attacker-controlled content on a trusted origin. If JavaScript is not filtered, any injected script runs with `friendly.com`’s origin and privileges. Even if only pure HTML is allowed, Eve can still embed iframes, images, forms, affiliate links, and meta-refreshes. Eve can monetize this in several ways:

1. **Advertising and affiliate-link injection.**  
   Eve embeds an ad-network iframe/script or affiliate links carrying her tracking ID. Every profile view creates ad impressions, and every click or purchase earns Eve money. With JavaScript she can dynamically insert ads, pop-unders, or rewrite links to include her affiliate ID.

2. **Forced redirects to monetized pages.**  
   Using `<meta http-equiv="refresh" ...>` or JavaScript such as `location = "https://eve.example/offer"`, Eve redirects visitors to an ad-supported site, a CPA offer, or a scam page that pays per view, click, or lead. The redirect is more effective because it originates from a trusted social-network page.

3. **Clickjacking / click fraud.**  
   Eve can overlay transparent links or iframes over the profile page so visitors accidentally click ads or affiliate links. This generates pay-per-click revenue without the visitor intentionally clicking.

4. **Cryptojacking.**  
   If JavaScript is accepted, Eve can load a browser-mining script, or iframe a mining page, that uses visitors’ CPU/GPU while they view the profile. The mined cryptocurrency is paid to Eve.

5. **Account/session theft and resale.**  
   XSS on `friendly.com` can read cookies not marked `HttpOnly`, perform actions as the victim, or display a fake login form to phish credentials. Eve can sell stolen accounts, or use them to send spam and affiliate links to more users, increasing her revenue. The visitor usernames learned in part A can also be sold as a list or used for targeted spam/advertising.

Thus Eve converts the stored HTML/XSS into money by monetizing the profile’s traffic—through ads, affiliate links, forced redirects, click fraud, or browser mining—and/or by stealing and selling accounts or visitor data. The key reason this works is that the injected content is displayed to many users and, when script is allowed, executes in `friendly.com`’s origin.
