# Question C.2 – Mitigation options besides full disclosure (1 point)

When the vendor is reluctant to fix a critical flaw in a business‑critical custom application, the bank can still reduce the risk without exposing the vulnerability to the public. The main alternatives are **technical mitigations**, **contractual / legal actions**, and **coordinated/managed disclosure**. Each option is described and justified below.

---

## 1. Technical (in‑house) mitigations  

| Mitigation | How it works | Why it reduces risk |
|------------|--------------|---------------------|
| **Network segmentation** – place the vulnerable component in a dedicated VLAN or air‑gapped subnet. | Only authorised hosts can reach the service; traffic is filtered by firewalls. | Limits the attacker’s foothold; even if an exploit is crafted, it cannot be launched from the Internet or from other internal zones. |
| **Application‑level hardening** – add input validation, output encoding, rate limiting, and strict authentication/authorization checks around the vulnerable entry point. | Reduces the attack surface that the zero‑day can exploit (e.g., mitigates injection or buffer‑overflow vectors). | Lowers the probability that a malicious payload reaches the vulnerable code path. |
| **Web‑Application Firewall (WAF) / Intrusion‑Prevention System (IPS) signatures** – create custom rules based on the vulnerability’s observable behaviour (e.g., specific payload patterns, anomalous request sizes). | Traffic matching the rule is blocked or logged before hitting the application. | Provides a “virtual patch” that stops known exploit attempts while a vendor fix is pending. |
| **Runtime protection** – enable address‑space layout randomisation (ASLR), DEP/NX, stack canaries, or use a host‑based intrusion‑detection agent that monitors for suspicious system calls. | Adds defence‑in‑depth; many exploits rely on predictable memory layout. | Makes exploitation significantly harder, even if the underlying code is flawed. |
| **Patch substitution / temporary hot‑fix** – if the source code is available (or can be reverse‑engineered under a legal licence), develop an internal patch that mitigates the vulnerability (e.g., disabling the vulnerable feature). | Provides an immediate fix that does not require the vendor’s cooperation. | Removes the exploitable code path from production, eliminating the vulnerability for the bank’s own environment. |

---

## 2. Contractual / Legal pressure  

| Action | Mechanism | Expected effect |
|--------|-----------|-----------------|
| **Invoke service‑level agreements (SLAs)** – cite clauses that obligate the vendor to deliver a “defect‑free” product within a defined remediation time. | Formal breach notice → possible penalties, credit, or contract termination. | Creates financial incentive for the vendor to prioritise a fix. |
| **Escalate to senior management & board** – document the risk, quantify potential loss (e.g., using CVSS × asset value), and obtain a mandate to enforce contractual remedies. | Drives higher‑level negotiation; may unlock legal budgets for litigation. | Increases pressure on the vendor and aligns risk‑acceptance decisions with governance. |
| **Regulatory notification** – inform FINMA or the Swiss Data Protection Authority (FADP) about the unresolved critical flaw. | Regulators can require remediation or impose sanctions on the vendor if the bank is deemed to have acted responsibly. | Adds external compliance pressure, motivating the vendor to act promptly. |
| **Threat of litigation** – threaten a claim for damages based on the vendor’s breach of duty of care (Swiss Code of Obligations Art. 2 & 97). | Legal action can be costly for the vendor and may compel a rapid fix. | Provides a strong bargaining chip while preserving the bank’s reputation. |

---

## 3. Coordinated / Managed disclosure  

| Step | What is done | How it mitigates risk |
|------|--------------|-----------------------|
| **Private disclosure to the vendor with a fixed deadline** (e.g., 30 days). | The bank sends a detailed technical report, asking for a patch by a specific date. | Gives the vendor a clear, enforceable timeline while keeping the flaw confidential. |
| **Involve a neutral third‑party** (e.g., the Swiss nCERT, an industry CERT, or a trusted security consultancy). | The third‑party mediates, validates the vulnerability, and may provide a temporary advisory to the bank. | Adds credibility to the request and can produce an “out‑of‑band” advisory that warns only the affected organisation. |
| **Escalate to a “responsible disclosure” channel** if the vendor fails after the deadline (e.g., disclose to nCERT, which can issue a limited public advisory after a final grace period). | The vulnerability becomes known to a broader audience, but only after the bank has exhausted all private remediation attempts. | Maintains responsible ethics, pressures the vendor, yet still gives the bank time to apply internal mitigations before a public alert is issued. |

---

## 4. Risk transfer / redundancy  

| Option | Description | Benefit |
|--------|-------------|--------|
| **Redundant system design** – build an alternative, independently developed component that performs the same critical function. | If the vulnerable app must be taken offline, business continuity is preserved. | Reduces the impact of a forced shutdown or a potential exploitation event. |
| **Insurance** – obtain cyber‑risk insurance covering losses from exploitation of known vulnerabilities. | The policy can reimburse for incident response, legal costs, and reputational damage. | Provides financial resilience while the technical fix is pursued. |

---

## Summary  

A full public disclosure is unnecessary and potentially harmful. The bank can **mitigate the risk** by:

1. **Deploying technical countermeasures** (segmentation, WAF/IPS signatures, runtime protections, or an internal hot‑fix).  
2. **Leveraging contractual and legal mechanisms** to compel the vendor to act.  
3. **Using a coordinated/managed disclosure process** with a clear deadline and, if needed, third‑party mediation.  
4. **Implementing redundancy and insurance** to limit business impact.

These actions together allow the bank to protect its assets, satisfy regulatory expectations, and preserve the confidentiality of the vulnerability until a proper patch is available.
