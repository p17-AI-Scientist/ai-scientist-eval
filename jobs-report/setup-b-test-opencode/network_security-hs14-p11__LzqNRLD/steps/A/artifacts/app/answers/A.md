# Question A: Vulnerability (2 points)

**Is it more cost‑effective for a cyber‑criminal to buy the latest vulnerability information or rather use some well‑known vulnerabilities to build a botnet?**

---

### 1. Definition of Cost‑effectiveness
Cost‑effectiveness may be expressed as the ratio
\[
\text{Benefit} / \text{Cost}
\]
where *Benefit* is the expected profit (or utility) obtained from a successful intrusion, and *Cost* comprises the monetary outlay, time, effort, and risk associated with acquiring and exploiting the vulnerability.

---
### 2. Buying Zero‑Day (Latest) Vulnerabilities
| Factor | Description | Impact on Cost‑effectiveness |
|---|---|---|
| **Purchase price** | Zero‑day exploits are sold on underground markets for **$10 k–$500 k** depending on the target and impact. | Large negative contribution to the denominator. |
| **Success probability** | Exploits that have not been disclosed are unknown to defenders; detection rates are very low (≈5–10 %). | High success → large numerator. |
| **Scope of use** | Typically tailored to a specific platform or product. Once patched, the exploit loses value. | Limited re‑usability → higher amortisation cost. |
| **Risk of law‑enforcement exposure** | High‑value transactions are monitored; payment often requires traceable crypto‑currencies. | Increases expected cost (legal risk). |
| **Time to develop weaponised payload** | Minimal; the exploit is already weaponised. | Reduces operational effort. |

Overall, the **expected profit** can be expressed as:
\[
E[\text{Profit}] = p_{\text{success}} \times V - C_{\text{purchase}} - C_{\text{operational}} - C_{\text{risk}}
\]
where \(V\) is the monetary value of the compromised assets. Because \(C_{\text{purchase}}\) dominates, the ratio is favourable only when \(V\) is extremely large (e.g., nation‑state espionage or ransomware against Fortune‑500 firms).

---
### 3. Using Well‑Known Vulnerabilities (e.g., CVE‑2017‑0144, CVE‑2021‑26855)
| Factor | Description | Impact on Cost‑effectiveness |
|---|---|---|
| **Acquisition cost** | Publicly disclosed; **free** or negligible cost to obtain the exploit code (often on GitHub or security forums). | Strong positive contribution. |
| **Success probability** | Defenders are aware; many organisations have applied patches. Success rate varies (10–30 % for unpatched hosts). | Lower numerator than zero‑day but still non‑zero. |
| **Scope of use** | Vulnerabilities are often **widely applicable** across many hosts; a single exploit can compromise thousands of machines. | Increases total expected profit. |
| **Re‑usability** | Exploit can be reused indefinitely until the vulnerable software is deprecated. | Lowers amortisation cost. |
| **Operational effort** | Requires **scanning** for unpatched hosts, building botnet‑C2 infrastructure, and maintaining the botnet. | Moderate increase in operational cost, but generally cheap (cloud VMs, open‑source tools). |
| **Detection risk** | Known signatures lead to AV/EDR detections; however, large‑scale botnets can rely on **low‑and‑slow** techniques to evade. | Increases risk of cleanup, but the cost is offset by scale. |

The expected profit becomes:
\[
E[\text{Profit}] = p_{\text{success}} \times V \times N - C_{\text{operational}}
\]
where \(N\) is the number of compromised hosts (often in the thousands) and \(C_{\text{operational}}\) is modest (a few hundred dollars for infrastructure). Since \(C_{\text{purchase}} = 0\), the denominator is dramatically smaller.

---
### 4. Comparative Reasoning
1. **Magnitude of Cost** – Buying a zero‑day incurs a **fixed high cost** that must be amortised over a limited number of successful attacks. Well‑known exploits have *near‑zero* acquisition cost.
2. **Expected Yield** – Botnets built on known vulnerabilities can **scale** to thousands of bots, generating recurring revenue (e.g., DDoS‑as‑a‑service, credential‑stealing, ransomware‑distribution). A single zero‑day typically yields a **one‑off** high‑value breach.
3. **Risk Management** – The criminal’s **risk exposure** (legal, detection) is higher when dealing with expensive, high‑profile zero‑days because the market draws attention. Using common vulnerabilities blends with background noise and reduces per‑attack attribution.
4. **Economies of Scale** – The cost‑effective frontier for cyber‑crime is defined by **low‑cost, high‑volume** operations. Well‑known vulnerabilities enable precisely that, whereas zero‑days are suited for *targeted* high‑value espionage, not for building a botnet.

---
### 5. Conclusion
For the **objective of building a botnet**, employing **well‑known, publicly disclosed vulnerabilities** is substantially more cost‑effective than purchasing the latest zero‑day exploit. The former offers negligible acquisition cost, high re‑usability, and the ability to compromise large numbers of hosts, which outweighs its lower per‑host success rate. Zero‑days become cost‑effective only when the target’s asset value justifies the substantial upfront purchase price and when the attacker needs a *single* high‑impact compromise.

**Therefore, the rational choice for a cyber‑criminal focused on botnet construction is to exploit well‑known vulnerabilities.**
