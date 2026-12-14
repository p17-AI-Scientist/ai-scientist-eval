# Question C.1: Full Disclosure when Vendor Is Hesitant (1 point)

**Prompt:** If the vendor of a business‑critical customized application is hesitant to fix a newly discovered critical vulnerability, will a full disclosure help you? Explain.

---

## 1. Definition of Full Disclosure in this Context
Full disclosure means **publicly releasing** all technical details of the vulnerability – description, proof‑of‑concept exploit, affected versions, and remediation steps – without first obtaining a fix from the vendor. The goal is to inform the broader community (including potential attackers) and to exert pressure on the vendor.

---
## 2. Stakeholder Objectives
| Stakeholder | Primary Objective | Impact of Full Disclosure |
|------------|-------------------|---------------------------|
| **Bank (IS‑Officer)** | Protect customers, assets, and reputation; achieve mitigation in a timely manner. | May force vendor to act faster, but also increases exposure to attackers before a patch exists. |
| **Vendor** | Preserve reputation, manage development resources, limit liability. | Public pressure can accelerate remediation, yet may damage reputation and trigger legal consequences. |
| **Attackers** | Exploit unpatched systems for profit or espionage. | Gain immediate knowledge of an exploitable flaw, increasing the risk to the bank. |
| **Regulators / Auditors** | Ensure organizations follow risk‑management standards (e.g., FINMA, GDPR). | Demonstrates proactive risk communication, but also highlights an unmanaged critical flaw. |

---
## 3. Benefits of Full Disclosure for the Bank
1. **Economic Pressure on Vendor** – Public scrutiny can compel the vendor to allocate resources and deliver a patch quickly, reducing the *time‑to‑remediation* (TTR).
2. **Legal & Compliance Documentation** – Showing that the bank attempted remediation and, when blocked, escalated publicly can be used as evidence of due diligence under Swiss banking law and GDPR breach‑notification requirements.
3. **Community Mitigation** – Other organisations using the same component become aware and may implement temporary mitigations (network filtering, compensating controls) that also protect the bank.
4. **Risk Transfer** – By disclosing, the bank transfers part of the liability to the vendor and the broader ecosystem; the vendor may become legally accountable for damages caused after the disclosure date.

---
## 4. Drawbacks and Risks
1. **Increased Attack Surface** – Until a patch is available, attackers gain a **free, validated exploit** and may target the bank directly, raising the probability of a breach (\(p_{\text{attack}}\) spikes).
2. **Regulatory Penalties** – If a breach occurs **after** disclosure but **before** mitigation, regulators may view the bank as having *exacerbated* the risk by releasing the exploit publicly.
3. **Contractual and Legal Repercussions** – The vendor may claim breach of the contractual confidentiality clause, potentially leading to lawsuits that could distract from remediation.
4. **Business Continuity Impact** – Public disclosure may erode customer confidence, causing reputational damage independent of any actual breach.

---
## 5. Decision Framework (Cost‑Benefit Analysis)
Let:
- \(C_{\text{fix}}\) = cost (time, money) of obtaining a patch from the vendor (including negotiations).
- \(C_{\text{exposure}} = p_{\text{attack}} \times L\) where \(L\) is the expected loss from a successful exploit.
- \(C_{\text{disc}}\) = reputational/legal cost of full disclosure (e.g., regulatory fine \(F\) plus brand impact \(B\)).
- \(\Delta T\) = expected reduction in remediation time after disclosure (e.g., vendor ships patch \(\Delta T\) weeks earlier).

**Full disclosure is advantageous when:**
\[
C_{\text{exposure}}^{\text{pre‑disc}} - C_{\text{exposure}}^{\text{post‑disc}} > C_{\text{disc}}
\]
That is, the **net reduction in exposure** due to faster patching outweighs the **additional risk** introduced by making the exploit public.

In practice, this inequality holds **only if**:
- The vendor’s *baseline* response time is unacceptably long (months).
- The bank can **immediately apply compensating controls** (e.g., network segmentation, WAF rules) that limit the attack surface while waiting for a fix.
- The regulatory environment recognises *responsible disclosure* as acceptable, mitigating the penalty component \(F\).

---
## 6. Conclusion
A full disclosure **can help** the bank **only under a narrow set of conditions**:
- The vendor’s reluctance translates into a **substantially delayed fix**; public pressure is likely to accelerate remediation.
- The bank is able to **rapidly implement mitigations** that reduce the effective attack surface, thereby keeping \(C_{\text{exposure}}\) low despite the public knowledge of the flaw.
- The bank has documented its attempts to work with the vendor, satisfying regulatory due‑diligence expectations.

If these conditions are **not** met—particularly if the bank cannot quickly limit exposure—full disclosure may **increase** the overall risk and could be counter‑productive. In that case, the preferred approach is a **coordinated disclosure**: continue private negotiations, apply internal mitigations, and, if the vendor remains uncooperative after a reasonable deadline, consider escalating to regulators or legal avenues rather than immediate public release.
