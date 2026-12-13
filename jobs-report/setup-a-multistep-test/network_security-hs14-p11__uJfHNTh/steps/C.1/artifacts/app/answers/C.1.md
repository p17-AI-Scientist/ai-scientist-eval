# Question C.1 – Full disclosure when the vendor is hesitant (1 point)

## Short answer  

A **full public disclosure** is *unlikely to help* the bank in the short‑term and may even increase risk. The primary benefit of disclosure is to exert pressure on the vendor to issue a fix, but the side‑effects – exposing the flaw to an adversary before a patch exists – outweigh that pressure for a *business‑critical* banking application. A more appropriate approach is **coordinated (private) disclosure** together with internal mitigation, escalation to senior management, and, if necessary, regulatory reporting.

---

## Why full disclosure is not a good solution in this context  

| Aspect | What a full disclosure does | Why it is detrimental for a Swiss bank |
|--------|-----------------------------|----------------------------------------|
| **Exposure window** | Publishes the vulnerability details to the entire Internet. | Attackers can immediately develop exploits and target the bank’s production system, which still runs the vulnerable code. The bank would suffer a *zero‑day* attack before any patch is available. |
| **Legal / regulatory obligations** | May satisfy a “good‑faith” principle but does not replace the *obligation to protect client data* under the Swiss Federal Act on Data Protection (FADP) and FINMA guidelines. | If an attack occurs after disclosure, regulators may argue that the bank **failed to take reasonable mitigation steps** (e.g., shielding the vulnerability) and could impose fines or sanctions. |
| **Contractual liability** | The contract with the external contractor likely contains clauses requiring the vendor to remediate security defects within a reasonable time. | Publicly exposing the flaw could be construed as a breach of confidentiality or non‑disparagement, potentially leading to legal disputes that distract from remediation. |
| **Business impact** *Reputation* | Media coverage of a critical flaw in a flagship banking app can erode customer trust. | The bank’s brand value and market share could decline faster than any pressure placed on the vendor to fix the issue. |
| **Negotiation leverage** | Public pressure can be a lever; the vendor might accelerate the fix to avoid bad publicity. | In the banking sector, the vendor may *defend* its product or claim “the bank is at fault for not following hardening guidelines,” diluting the pressure effect. Moreover, the vendor may even **withhold the patch** to avoid admitting liability, prolonging exposure. |
| **Alternative remediation paths** | None – the vendor is the only source of a proper fix. | The bank can still **apply temporary mitigations** (e.g., network segmentation, WAF rules, input sanitisation) while negotiating a patch; full disclosure removes the ability to keep those mitigations confidential. |

---

## Recommended course of action instead of full disclosure  

1. **Escalate internally** – Inform senior management, the risk‑management committee, and the legal department. Document the risk, potential impact, and the vendor’s lack of responsiveness.  
2. **Apply compensating controls** –  
   * **Network isolation** (e.g., air‑gap the vulnerable component).  
   * **Application‑level hardening** (input validation, rate limiting).  
   * **Monitoring** (IDS/IPS signatures derived from the vulnerability description, even if not public).  
3. **Perform a coordinated disclosure** –  
   * Set a **reasonable deadline** (e.g., 30 days) for the vendor to deliver a patch, documented in writing.  
   * If the deadline passes, involve **industry bodies** (e.g., Swiss Crypto Forum, FINMA) and consider **regulatory reporting** (FINMA expects banks to report material cyber‑risk events).  
4. **Legal pressure** – Cite contractual Service Level Agreements (SLAs) and the vendor’s obligation under the Swiss Code of Obligations to deliver defect‑free software. Threaten to invoke **termination clauses** or claim damages if remediation is not forthcoming.  
5. **If the vendor still refuses** – Consider **ethical disclosure** to a trusted third party (e.g., a national Computer Emergency Response Team – nCERT) who can mediate with the vendor and, if necessary, issue a coordinated public advisory *after* the vendor is given a final chance to patch.

---

## Conclusion  

While full public disclosure can be a powerful lever in some open‑source or consumer‑software scenarios, for a **critical, custom banking application** it would most likely **increase the bank’s exposure** and **violate regulatory expectations**. The prudent strategy is to pursue a **coordinated, private disclosure** backed by strong internal mitigations and formal escalation, reserving public disclosure only as a last resort after all reasonable remediation avenues have been exhausted.
