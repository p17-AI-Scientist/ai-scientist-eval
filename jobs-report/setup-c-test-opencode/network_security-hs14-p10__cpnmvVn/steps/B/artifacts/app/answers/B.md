# Answer B – Monetizing the Vulnerability (2 points)

**Goal:** Explain concrete ways Eve can turn the XSS flaw in the *about‑me* section of her *friendly.com* profile into a source of revenue.

---

## 1️⃣ Direct Advertising via Click‑jacking / Forced Redirection

1. **Inject a hidden `<iframe>` or `<a>` element** that loads an advertiser’s landing page.
2. Style the element to be **invisible** or overlay it on a clickable UI component (e.g., the logout button).  When the victim clicks what appears to be a legitimate button, the click is actually performed on the attacker‑controlled ad.
3. The advertiser pays per‑click (CPC) or per‑impression (CPM).  Because the click originates from a real user on the legitimate domain, the ad network registers a valid interaction, and Eve receives the associated revenue (or a share from an affiliate arrangement).

**Sample payload** (simplified):
```html
<script>
  // Create an invisible iframe that loads the advertiser
  const iframe = document.createElement('iframe');
  iframe.src = 'https://ad-network.example.com/track?cid=12345';
  iframe.style.position = 'absolute';
  iframe.style.top = '0';
  iframe.style.left = '0';
  iframe.style.width = '100%';
  iframe.style.height = '100%';
  iframe.style.opacity = '0';
  document.body.appendChild(iframe);
</script>
```
Each page view of Eve’s profile generates an impression; each click on a disguised element registers a click‑through.

---

## 2️⃣ Affiliate‑Link Harvesting and Referral Fees

1. Embed **affiliate links** (e.g., `https://shop.example.com/?ref=EVEID`) in the injected HTML.
2. Use JavaScript to **automatically open** those links in a new tab or to **replace** legitimate links on the page with the affiliate version.
3. When the victim follows the link and makes a purchase, the affiliate program credits Eve’s account.

Because the malicious script runs for every logged‑in visitor, the number of referral hits can be large, turning a single profile into a high‑traffic affiliate funnel.

---

## 3️⃣ Data‑as‑a‑Service – Selling Harvested User Information

1. The XSS payload (as described in Question A) extracts **usernames**, **session identifiers**, or other publicly displayed personal data.
2. Eve sends this data to her own server, storing a database of active usernames.
3. She can **sell** this list to third‑parties interested in targeted phishing, spam campaigns, or credential‑stuffing attacks.  Even though the data is “public” on the site, bundling it as a ready‑to‑use list adds value.

Monetisation can be a one‑off payment per thousand usernames (CPM) or a subscription for continuous updates.

---

## 4️⃣ Ransomware‑style Extortion (Indirect Monetisation)

1. Eve could use the XSS to **inject a notice** into the victim’s page, claiming that the site has been compromised and demanding a payment to “remove the exploit”.
2. The notice can include a **payment link** (e.g., a Bitcoin address) and a deadline.
3. While ethically questionable, this technique has been observed in the wild and can generate small amounts of cash.

---

## 5️⃣ Selling the XSS Exploit as a Service (XaaS)

1. After proving the vulnerability works, Eve can **package the payload** and offer it to other malicious actors for a fee.
2. The service may include customisation (e.g., branding the affiliate links) and a “hosting” component that collects the exfiltrated data.
3. This model converts a single technical capability into recurring income.

---

## 6️⃣ Summary of Monetisation Paths
| Method | Mechanism | Revenue Model |
|---|---|---|
| Click‑jacking / forced redirection | Invisible ad iframe or overlay on genuine UI elements | CPC / CPM from ad networks |
| Affiliate link injection | Automatic opening or replacement of links with affiliate IDs | Commission per sale or click |
| Sale of harvested usernames | Collect usernames via XSS and sell the list | Fixed price per record / subscription |
| Extortion notice | Display payment demand on victim’s page | Direct cryptocurrency payment |
| Exploit‑as‑a‑Service | Provide payload and data‑collection backend to buyers | Service fee / recurring subscription |

Each of these approaches leverages the **same underlying XSS vector**—the ability to run arbitrary JavaScript in the browsers of authenticated visitors.  By turning the technical flaw into a traffic source, data source, or intimidation tool, Eve can derive monetary gain despite the platform’s original privacy guarantees.

---

**Therefore, Eve can monetise the XSS vulnerability through advertising fraud, affiliate referrals, selling harvested data, extortion, or by commercialising the exploit itself.**
