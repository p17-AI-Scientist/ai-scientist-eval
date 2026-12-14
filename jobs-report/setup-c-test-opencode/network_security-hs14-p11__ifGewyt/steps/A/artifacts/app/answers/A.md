# Question A — Vulnerability (2 points)

**Answer:** It is significantly more cost-effective for a cyber criminal to use well-known vulnerabilities to build a botnet rather than buy the latest vulnerability information. This conclusion follows from three dimensions: **economic cost**, **attack surface (scale of exploitable targets)**, and **tooling / automation maturity**.

---

## 1. Economic Cost

Purchasing up-to-date (typically zero-day or near-zero-day) vulnerability information is expensive. On underground markets, verified zero-day exploits are routinely priced from **tens of thousands to several million US dollars**, depending on severity and reach (e.g., operating system kernel, browser, or remote code execution in widely used software). Even when discounted through brokered resales, the capital outlay is substantial.

By contrast, exploits for well-known vulnerabilities are essentially **free**. Public proof-of-concept (PoC) code is available on GitHub, Exploit-DB, and Metasploit. The criminal needs only to invest time in scripting and scanning — no upfront capital expenditure is required. This near-zero marginal cost dramatically improves the return on investment (ROI).

---

## 2. Attack Surface and Scale of Targets

Well-known vulnerabilities (e.g., **EternalBlue/CVE-2017-0144**, **Log4Shell/CVE-2021-44228**, **Shellshock/CVE-2014-6271**) affect millions to billions of devices globally. A large fraction of these targets remain **unpatched** for long periods — or indefinitely, in the case of IoT devices, legacy embedded systems, or organizations with poor patch management.

Studies have consistently shown that **a majority of Internet-connected hosts** run vulnerable software well past the point of patch availability. This means a criminal leveraging a well-known vulnerability can cast a very wide net and achieve massive compromise volumes at near-zero cost per compromise.

Zero-day vulnerabilities, while harder to detect, typically affect **fewer targets**:
- They are often more narrowly scoped.
- Even when broad, the pool of potential victims is the entire install base, but the **one-time acquisition cost** must be amortized over a smaller and less predictable number of compromises.
- Once the vulnerability is disclosed, the exploit window closes rapidly as defenders patch.

For botnet construction — which fundamentally relies on **volume** (enormous numbers of compromised machines) — the scale of exploitable targets with well-known vulnerabilities is far superior.

---

## 3. Tooling and Automation Maturity

Well-known vulnerabilities benefit from **mature, highly automated tooling**:

| Category | Examples |
|---|---|
| Exploit frameworks | Metasploit, Cobalt Strike, Empire |
| Vulnerability scanners | Nessus, OpenVAS, Nmap scripts |
| Automated botnet droppers | Custom scripts using known CVE modules |
| Credential attacks | Hashcat, John the Ripper, Hydra |

These tools enable criminals to **scan, exploit, and maintain access at scale** with minimal human intervention. The automation reduces the per-compromise labour cost to near zero.

For zero-day exploits, mature tooling is virtually nonexistent. Each exploitation requires manual development, custom scripting, and significant trial-and-error, driving up the time and expertise cost per compromise.

---

## 4. Detection Risk — A Partial Counterargument

It is true that well-known vulnerabilities are easier for defenders to detect and block:
- Signature-based IDS/IPS rules exist.
- Patches are widely available.
- Endpoint detection and response (EDR) tools can detect known exploitation patterns.

However, this mitigation is **imperfect in practice** because:
1. **Patch lag** is significant — many systems run vulnerable software for months or years after a patch is released.
2. **Defensive coverage is incomplete** — not every host runs a well-configured IDS, and IoT/embedded devices often lack any endpoint protection.
3. **Detection does not equal prevention** — even signature-based detection does not always block the exploit in time, especially against automated, high-volume scanning campaigns.

Zero-day vulnerabilities are harder to detect, but this benefit is outweighed by their **higher cost and narrower impact**. A criminal building a botnet prioritises compromise volume, and the combination of free exploits + vast unpatched target populations + mature automation makes well-known vulnerabilities decisively more cost-effective.

---

## Conclusion

Using well-known vulnerabilities is the more cost-effective strategy for a cyber criminal building a botnet. The **near-zero acquisition cost**, the **massive number of exploitable targets** (due to incomplete patching), and the **high degree of automation** achievable with mature tooling all combine to maximise the criminal's ROI. While zero-day vulnerabilities offer a detection advantage, their high cost and limited scale make them unsuitable for the volume-driven objective of botnet construction.
