# Question A – Vulnerability (2 points)

**Is it more cost‑effective for a cyber criminal to buy the latest vulnerability information or rather use some well‑known vulnerabilities to build a botnet?**

---

### 1. Meaning of cost‑effectiveness
In a criminal operation the relevant costs are:
1. **Acquisition** – price paid for the exploit (zero‑day market, subscription, or free public source).
2. **Development / integration** – engineering effort to embed the exploit in malware, test on target platforms and add evasion.
3. **Operation** – C2 servers, bandwidth, hosting, and maintenance of the botnet.
4. **Risk** – probability of detection, takedown or legal action, which translates into an expected loss of revenue.
Cost‑effectiveness = expected profit / total cost. The option that yields the highest profit per unit cost wins.

---

### 2. Buying the latest (zero‑day) vulnerability
| Aspect | Typical situation |
|--------|--------------------|
| Acquisition price | $10 k–$500 k+ for a high‑impact zero‑day. |
| Exploit reliability | Near‑100 % success on unpatched targets; bypasses many mitigations. |
| Target surface | Small, high‑value set (large enterprises, critical infrastructure). |
| Detection risk | Low at first because signatures are unknown, but the window shrinks to days‑weeks after disclosure. |
| Development time | Significant – weaponisation, delivery chain, testing across OS versions. |
| Revenue per victim | Very high (ransom, data theft), but limited total number of victims. |

**Result:** The huge upfront cost and limited victim pool make the expected profit per dollar relatively low unless the attacker can sell the exploit or extort a very rich target.

---

### 3. Using well‑known vulnerabilities to build a botnet
| Aspect | Typical situation |
|--------|--------------------|
| Acquisition price | Free – the vulnerability is publicly disclosed. |
| Exploit reliability | Varies; many defenses exist, but exploits are well‑tested and mature. |
| Target surface | Very large – any unpatched system on the Internet. |
| Detection risk | Higher because signatures are already in AV/EDR, but the botnet can use fast‑flux, domain‑generation, and other evasion techniques to stay alive. |
| Development time | Low – code is widely available and can be reused with minimal changes. |
| Revenue per victim | Lower (spam, click‑fraud, DDoS‑as‑a‑service), but the sheer scale (hundreds of thousands to millions of bots) multiplies total income. |

**Result:** The total cost is near‑zero, development effort is small, and the large botnet size compensates for the lower per‑victim profit. Expected profit per dollar is therefore much higher.

---

### 4. Conclusion
For most cyber‑criminal business models, using well‑known, publicly disclosed vulnerabilities to build a large botnet is more cost‑effective than paying large sums for a fresh zero‑day. The zero‑day route is justified only when the attacker targets a single high‑value asset and can monetize the exploit at a premium (e.g., targeted ransomware or state‑sponsored espionage).