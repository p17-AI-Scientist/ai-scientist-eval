# Question C.2: Mitigation Options Aside from Full Disclosure (1 point)

**Can the Information Security Officer mitigate the risk of a critical vulnerability in a vendor‑provided, business‑critical custom application without resorting to full disclosure?**

---

## 1. Immediate Technical Controls (Compensating Controls)
| Control | How it reduces risk | Practical considerations |
|---------|--------------------|--------------------------|
| **Network segmentation** | Isolate the vulnerable application from the rest of the bank’s internal network, limiting an attacker’s ability to move laterally after exploitation. | Requires firewall/SD‑WAN policies; may impact business workflows and must be documented for compliance. |
| **Application‑level hardening** | Disable or restrict the vulnerable functionality (e.g., turn off a specific API endpoint, remove optional modules, enforce stricter input validation via a reverse‑proxy). | Must be tested to ensure that disabling does not break critical business processes. |
| **Access control tightening** | Enforce least‑privilege accounts, multi‑factor authentication, and role‑based access for users of the application. | Reduces the attacker’s attack surface and the impact of a successful exploit. |
| **Runtime monitoring & IDS/IPS signatures** | Deploy host‑based intrusion detection (HIDS) or network‑based IDS signatures that detect the exploit’s characteristic behavior (e.g., unusual system calls, malformed packets). | Requires creation of custom signatures; can be updated quickly once the exploit pattern is known. |
| **Patch‑level mitigation** | If the vulnerability stems from a mis‑configuration or a known insecure default, apply configuration changes or system updates that close the gap without waiting for the vendor’s code change. | May involve updating underlying libraries or OS patches that are already available. |
| **Web‑application firewall (WAF) rules** | For web‑exposed components, add rules that block malicious payloads associated with the exploit (e.g., specific request patterns, suspicious parameter values). | WAF rules must be carefully tuned to avoid false positives. |

## 2. Contractual & Legal Levers
1. **Escalate through contractual clauses** – Most software‑as‑a‑service or custom‑software contracts contain **security‑maintenance obligations** (e.g., a “security‑support” clause or service‑level agreement).  Citing these can compel the vendor to provide a fix or at least a temporary patch.
2. **Invoke regulatory pressure** – In the Swiss banking sector, FINMA requires timely remediation of material security risks.  Notifying the regulator can force the vendor to act without public disclosure.
3. **Demand a security addendum** – Request a formal amendment that specifies a **remediation deadline** and consequences (e.g., right to terminate the contract or seek damages) if not met.

## 3. Collaborative Mitigation with the Vendor
| Approach | Steps | Rationale |
|----------|------|-----------|
| **Joint Incident‑Response (IR) workshop** | Organise a meeting with the vendor’s security team, share proof‑of‑concept (PoC) details under a non‑disclosure agreement (NDA), and co‑develop a temporary workaround. | Keeps the vulnerability confidential while leveraging the vendor’s expertise. |
| **Co‑development of a patch** | Provide the vendor with the vulnerability analysis and request a **patch‑development sprint**; allocate internal resources to test the patch rapidly. | Accelerates remediation without external exposure. |
| **Third‑party security audit** | Commission an independent security firm to assess the application and produce a **private advisory** for both the bank and the vendor. | Adds external pressure and expertise while staying off‑record. |

## 4. Risk Transfer & Business Continuity
1. **Insurance** – Activate cyber‑risk insurance coverage for potential losses stemming from the vulnerability, ensuring the bank can recover financially if an incident occurs before a fix.
2. **Business‑continuity planning** – Define a **fallback operational mode** (e.g., manual processing, alternative system) that can be enacted if the vulnerable component must be taken offline temporarily.

## 5. Communication‑Only Strategies (Non‑public)
- **Internal stakeholder briefing** – Inform senior management, audit committees, and affected business units about the risk and the interim controls.  This aligns expectations and secures resources for mitigation.
- **Customer notification (private)** – Where contractual obligations exist (e.g., SLAs with corporate clients), issue a **private advisory** describing the risk and the steps clients should take (e.g., monitoring logs, applying configuration changes).

---

## 6. Synthesis and Recommendation
1. **First‑line mitigation** should be the deployment of **compensating technical controls** (segmentation, hardened configuration, monitoring) to shrink the attack window.
2. Simultaneously, **exercise contractual and regulatory mechanisms** to obtain a concrete remediation commitment from the vendor.
3. Maintain **close collaboration** with the vendor under an NDA to produce a **temporary or permanent patch** without public exposure.
4. Document every action, update the bank’s **risk register**, and prepare **business‑continuity** measures should the vulnerability be exploited before a fix is available.

By following this layered approach, the bank can **substantially reduce the immediate risk** while preserving the option to disclose publicly only as a last resort if all private remediation pathways fail.

---

*Thus, multiple viable alternatives exist to full disclosure, each leveraging technical, contractual, regulatory, and collaborative avenues to mitigate the vulnerability’s impact.*