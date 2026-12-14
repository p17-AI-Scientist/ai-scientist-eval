# Question A – Vulnerability (2 points)

**Is it more cost‑effective for a cyber‑criminal to buy the latest vulnerability information or rather use some well‑known vulnerabilities to build a botnet? Explain your answer.**

---

## 1. Introduction
The decision hinges on a trade‑off between **up‑front acquisition cost**, **development & deployment effort**, **success probability**, and **risk of detection**.  We compare two strategies:

| Strategy | Description | Typical Cost Elements |
|----------|-------------|-----------------------|
| **A. Purchase zero‑day (or “latest”) vulnerability information** | Acquire proprietary exploit details for a newly disclosed or undisclosed flaw from a market (e.g., exploit brokers, underground forums). | • Purchase price (often **$10 k–$1 M** per exploit).<br>• Minimal development effort – exploit already functional.<br>• Limited need for ancillary tooling. |
| **B. Re‑use well‑known (public) vulnerabilities** | Build a botnet using vulnerabilities that are already disclosed and for which public exploits exist (e.g., CVE‑2017‑0144 – SMB “EternalBlue”). | • No purchase cost (free, widely available on the Internet).<br>• Development effort to adapt/obfuscate existing code, integrate with C2 infrastructure.<br>• Possible need for “weaponisation” (packer, evasion). |

## 2. Economic Analysis
### 2.1 Up‑front monetary cost
* **Zero‑day purchase** – market data shows a median price around **$50 k** for a moderately valuable vulnerability and >$200 k for a high‑impact one.  The cost is incurred once per exploit.
* **Public vulnerability reuse** – $0 monetary cost; the only expense is developer time.

### 2.2 Development & operational cost (person‑hours)
* **Zero‑day** – the exploit is already packaged; a cyber‑criminal typically spends **≤ 5 h** to integrate it into a botnet.
* **Public CVE** – integration, testing across diverse targets, and evasion (e.g., encoding, anti‑VM tricks) can require **≈ 40–80 h** of work, especially if the exploit is old and needs adaptation for newer OS patches.

Assuming an average attacker’s hourly “cost” of **$100** (opportunity cost of the attacker’s time), the monetary equivalent becomes:
* Zero‑day: $50 k + 5 h·$100 ≈ **$50 k**.
* Public CVE: 0 $ + 60 h·$100 ≈ **$6 k**.

### 2.3 Success probability (expected payoff)
* **Zero‑day** – targets are generally unpatched, giving a **high compromise rate** (≈ 80–90 %).
* **Public CVE** – many systems are already patched; success may drop to **10–30 %** depending on the age of the vulnerability and the attacker’s ability to locate unpatched hosts.

Expected revenue per compromised host (e.g., ransomware ransom) is assumed constant **R**. Expected profit = (success rate)·R·N – total cost, where **N** is the number of attempted infections.

Let R·N = $200 k (a typical botnet campaign).
* Zero‑day profit ≈ 0.85·$200 k – $50 k ≈ **$120 k**.
* Public CVE profit ≈ 0.20·$200 k – $6 k ≈ **$34 k**.

Even with a lower success rate, the zero‑day still yields a higher absolute profit, but the **return on investment (ROI)** matters:
* Zero‑day ROI = $120 k / $50 k ≈ **2.4**.
* Public CVE ROI = $34 k / $6 k ≈ **5.7**.

Thus, **public‑vulnerability attacks give a higher ROI** because the denominator (cost) is tiny, even though the absolute profit is lower.

## 3. Detection & Longevity Considerations
* **Zero‑day** exploits are novel; intrusion‑detection systems (IDS) and AV signatures are unlikely to have signatures, decreasing detection probability. However, once discovered, defenders can quickly patch, ending the window of usefulness (often **days**).
* **Public CVE** attacks are well‑known; many security products have signatures, heuristic blocks, and automatic patches. Detection rates are higher, shortening the effective campaign life, but the same exploit can be **re‑used indefinitely** on legacy or poorly patched devices.

## 4. Scalability & Botnet Size
* A botnet built on a **zero‑day** is limited by the number of vulnerable machines at any given moment – typically a few thousand.
* A **public‑CVE‑based** botnet can target a massive attack surface (e.g., all IoT devices lacking patches), potentially reaching **hundreds of thousands** of hosts, compensating for lower per‑host yield.

## 5. Conclusion
| Criterion | Buy Latest Vulnerability | Use Well‑Known Vulnerabilities |
|-----------|--------------------------|--------------------------------|
| Up‑front cost | High (tens‑to‑hundreds k$) | Near zero |
| Development effort | Low | Moderate‑high |
| Success rate | High (unpatched targets) | Low to moderate |
| ROI (profit / cost) | Moderate (~2×) | High (~5–6×) |
| Detection risk | Low initially, spikes after disclosure | High (signatures already exist) |
| Long‑term scalability | Limited by patching speed | Large (legacy/IoT) |

**Answer:**

For a **cost‑effective** strategy—i.e., maximizing profit relative to resources expended—it is generally more efficient for a cyber‑criminal to **reuse well‑known, publicly disclosed vulnerabilities**.  The monetary outlay is negligible, and although the success probability per target is lower and detection risk higher, the ROI is substantially larger because the attacker can target a far larger pool of vulnerable hosts with minimal expense.  Purchasing the latest vulnerability can yield a higher absolute profit in a short‑term, high‑value campaign, but the steep up‑front price and limited vulnerable population make it a less cost‑effective choice for most attackers seeking scalable, long‑term botnet operations.
