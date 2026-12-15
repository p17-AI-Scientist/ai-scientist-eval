**Answer – C.1**

When the vendor of a critical, custom‑made application is reluctant to remediate a newly discovered vulnerability, a **full public disclosure** is generally **not** the most helpful course of action for the bank’s immediate risk mitigation. The reasons are examined below.

---

### 1. Purpose of Full Disclosure  

Full disclosure means publishing all technical details of the flaw (vector, proof‑of‑concept, affected versions) **without** waiting for a vendor‑supplied fix. Its intended benefits are:

| Intended Benefit | How it works |
|------------------|--------------|
| **Pressure the vendor** to release a patch quickly | Public scrutiny and possible reputational damage motivate the vendor. |
| **Inform the wider community** so that defenders can implement mitigations | Other organisations can apply work‑arounds, block payloads, or monitor for exploitation. |
| **Advance security research** by making the vulnerability a public knowledge‑base entry. | Researchers can study it, propose better fixes, or develop detection signatures. |

---

### 2. Why Full Disclosure May Not Help the Bank  

| Factor | Explanation |
|--------|-------------|
| **Immediate exposure to attackers** | Once the details are public, any adversary—state‑sponsored or criminal—can develop exploits instantly. The bank’s own systems become a ready‑made target before a patch or mitigation exists. |
| **Lack of alternative controls** | For a *business‑critical* custom application, the bank often cannot disable or replace the software without severe operational impact. If a patch is unavailable, the only short‑term defence would be *network‑level* or *host‑level* mitigations (e.g., firewall rules, IDS signatures). Full disclosure does not automatically provide those mitigations. |
| **Legal and contractual obligations** | Swiss banking law (FINMA regulations) requires banks to maintain **reasonable security**. Publicly exposing a known, unpatched flaw could be viewed as negligent, especially if the bank had the opportunity to request a fix earlier. |
| **Vendor‑bank relationship** | Aggressive public disclosure may damage the trust relationship with the external contractor, reducing the likelihood of any future collaborative remediation (e.g., a custom hot‑fix, source‑code audit). |

Consequently, a full disclosure could **increase risk** faster than it reduces it, providing little tangible benefit to the bank’s risk posture.

---

### 3. More Effective Alternatives  

| Step | Rationale |
|------|-----------|
| **Coordinated (private) disclosure** to the vendor with a defined deadline (e.g., 30 days) | Gives the vendor a realistic window to develop a fix while preserving secrecy from attackers. |
| **Escalate internally** – involve senior management, legal, and procurement | Demonstrates the business impact and may compel the vendor to allocate resources. |
| **Invoke contractual clauses** (e.g., service‑level agreement, “security‑by‑design” obligations) | May give the bank a right to demand remediation, impose penalties, or terminate the contract. |
| **Implement temporary mitigations** (network segmentation, application‑level firewalls, intrusion‑prevention signatures) | Reduces the attack surface without needing a vendor patch. |
| **Consider a third‑party audit / independent code review** | If the vendor refuses, an external security firm can produce a custom hot‑fix or at least verify the exploitability. |
| **Prepare a contingency plan** (e.g., migration to an alternative solution) | If the vendor remains uncooperative, the bank must have an exit strategy to avoid prolonged exposure. |

These actions preserve confidentiality of the vulnerability while still applying pressure on the vendor and allowing the bank to protect itself.

---

### 4. When Full Disclosure Might Be Justified  

Full disclosure could become a **last‑resort** measure only if:

1. The vendor **explicitly refuses** any remediation or mitigation for an **unbounded period** (e.g., > 90 days), **and**
2. The bank has exhausted all contractual, legal, and technical mitigations, and
3. Continuing secrecy would leave the bank, its customers, or the financial system at **greater systemic risk** (e.g., the vulnerability is likely to be discovered independently by a hostile actor).

Even in that scenario, the disclosure should be **responsible**: alert industry‑wide information‑sharing bodies (e.g., CERT, FS‑CERT) prior to public release, provide a clear timeline, and include recommended mitigations.

---

### 5. Conclusion  

In the context of a **critical, business‑critical custom application** and a **reluctant vendor**, a full public disclosure **does not** help the bank. It would:

* expose the bank to immediate exploitation,
* provide no immediate remediation,
* potentially breach compliance obligations, and
* jeopardise future cooperation with the vendor.

A **coordinated, private disclosure** combined with contractual pressure, internal escalation, and temporary technical mitigations is the more prudent and effective approach. Full disclosure should be reserved for the exceptional case where the vendor permanently refuses to act and all other mitigation paths have been exhausted.
