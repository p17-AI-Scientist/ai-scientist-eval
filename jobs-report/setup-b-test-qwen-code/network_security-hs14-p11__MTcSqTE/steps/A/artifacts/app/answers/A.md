# Question A: Vulnerability (2 points)

**Is it more cost‑effective for a cyber criminal to buy the latest vulnerability information or rather use some well‑known vulnerabilities to build a botnet?**

---

### 1. Cost components of each approach
| Factor | Buying the latest vulnerability | Exploiting well‑known vulnerabilities |
|--------|--------------------------------|--------------------------------------|
| **Acquisition cost** | Market price for zero‑day or private exploit (typically **$10 k–$500 k** per vulnerability, depending on severity, target, and exclusivity) | Minimal – public disclosures, security advisories, or open‑source exploit code are freely available. |
| **Development & integration cost** | Requires **reverse‑engineering**, **payload development**, and **testing** on the specific target infrastructure; often needs specialized expertise (higher labour cost). | Already‑written exploit code can be reused with minor modifications; integration effort is low. |
| **Maintenance / evasion cost** | New exploits are unknown to defenders; however, once disclosed they become patched quickly, forcing **continuous re‑investment**. | Public exploits are widely known; many defenders have signatures. To stay viable, the attacker must **implement evasion techniques** (obfuscation, polymorphism) which adds modest ongoing cost. |
| **Success probability** | High initial success because the vulnerability is **unpatched** and unknown to defenders; but **short‑lived** (days to weeks). | Lower per‑attempt success due to existing signatures, but the **large attack surface** (many unpatched devices) can compensate. |
| **Potential revenue** | High‑value targets (e.g., critical infrastructure, high‑value enterprises) can yield **large one‑off payouts** (ransomware, data theft). | Botnet revenue is **steady and scalable** (e.g., DDoS‑as‑a‑service, click‑fraud) with lower per‑node profit but larger volume. |

### 2. Economic analysis
1. **Up‑front investment**
   - Zero‑day purchase: **$10 k–$500 k** (or more) is a lump‑sum cost.
   - Public exploits: essentially **$0** (aside from time to locate suitable code). 
   
2. **Return on Investment (ROI)**
   - For a zero‑day, ROI = (Revenue from a single successful high‑value intrusion) ÷ (Acquisition + development cost).  If a ransomware campaign yields **$1 M** after a single breach, ROI can be >10×, but the opportunity window is narrow.
   - For a botnet built on known vulnerabilities, ROI = (Monthly botnet income × botnet lifetime) ÷ (Development + evasion cost).  Assuming a modest botnet of **10 k nodes** earning **$0.10 per node per day**, monthly revenue ≈ **$30 k**.  Over a year, revenue ≈ **$360 k** with near‑zero acquisition cost, giving a high cumulative ROI.

3. **Risk of failure**
   - Zero‑day: If the exploit is detected early or the target patches unexpectedly, the whole investment may be lost.
   - Known vulnerability: Failure of individual infections is mitigated by the **large number of attempts**; the attacker can afford a higher miss rate.

### 3. Scalability considerations
- **Zero‑day exploits** are **single‑use** or low‑scale: they target specific systems; scaling to thousands of victims would require many distinct exploits.
- **Well‑known vulnerabilities** (e.g., CVE‑2017‑0144 – EternalBlue, CVE‑2021‑3156 – Sudo) affect millions of devices.  The attacker can **automate mass‑infection** with a single exploit chain.

### 4. Practical observations from threat‑intel reports
- Botnets such as **Mirai**, **Bashlite**, and **Emotet** historically relied on *default credentials* and *publicly disclosed* vulnerabilities, achieving **hundreds of thousands** of bots at negligible cost.
- High‑profile ransomware groups (e.g., **REvil**, **Conti**) often purchase zero‑days for targeted extortion, indicating the model is viable **only when a single high‑value payout outweighs the purchase price**.

### 5. Conclusion
- **For building a botnet**, using well‑known vulnerabilities is **more cost‑effective** because the acquisition cost is essentially zero, the development effort is low, and the attacker can scale to a large number of compromised hosts, generating steady revenue with a favorable ROI.
- **Buying the latest vulnerability** may be justified when the attacker seeks a *single, high‑value* compromise where the potential payout far exceeds the purchase price and the window of unpatched exposure is sufficient.  However, for the typical botnet business model, the economics favor **exploiting existing, public vulnerabilities**.

**Therefore, the answer is: it is more cost‑effective to use well‑known vulnerabilities when the goal is to build a botnet.**
