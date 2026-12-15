## Question C.2 – Alternatives to Full Disclosure  

When the vendor is reluctant to remediate a critical vulnerability in a custom, business‑critical application, a **full public disclosure** is usually a last resort because it may expose the bank (and its customers) to immediate exploitation.  Several other, more controlled, approaches can be taken to mitigate the risk while still encouraging a fix.  Below are the main options, together with the reasoning why each can be effective in this particular situation.

---

### 1. Coordinated (or Responsible) Disclosure  

| Step | Rationale |
|------|-----------|
| **a. Private notification to the vendor** – Send a detailed, reproducible report (including PoC) under a non‑disclosure agreement (NDA). | Creates a formal record that the vendor has been informed and gives them a defined window (e.g., 30–90 days) to respond. |
| **b. Set a remediation deadline** – Agree on a realistic timeline (e.g., 60 days) that reflects the severity and business impact. | Aligns expectations and prevents indefinite postponement. |
| **c. Offer assistance** – Propose to work together on a temporary workaround or a test patch. | Demonstrates goodwill and may reduce the vendor’s resistance caused by fear of “breaking” the product. |
| **d. Involve a third‑party mediator (if needed)** – e.g. a relevant industry‑wide CSIRT or a trusted security consultancy. | Provides an impartial pressure point and can help negotiate a fix without public exposure. |
| **e. Conditional public disclosure** – State that if the vendor does not remediate within the agreed window, the vulnerability will be disclosed publicly. | Gives the vendor a clear incentive while still protecting the bank until the deadline expires. |

*Why it works*: Coordinated disclosure balances the need to protect the bank’s assets (by keeping the exploit private while a fix is being developed) with the ethical responsibility to eventually disclose the flaw, which encourages the vendor to act.

---

### 2. Compensating Controls / Risk Mitigation  

Even before a permanent fix exists, the bank can reduce the attack surface with technical and procedural measures:

| Control | How it mitigates the vulnerability |
|---------|--------------------------------------|
| **Network segmentation** – Isolate the vulnerable application in a hardened DMZ or VLAN, with strict firewall rules limiting inbound/outbound traffic. | Limits the reach of any attacker who manages to exploit the flaw. |
| **Application‑level hardening** – Disable unnecessary modules, enforce least‑privilege accounts, enforce strong authentication (MFA) for all users of the app. | Reduces the set of actions an attacker can perform after exploitation. |
| **Intrusion detection & prevention (IDS/IPS)** – Deploy signatures or anomaly‑based detection that target the specific exploit pattern (e.g., malformed requests). | Increases the likelihood of early detection and blocks exploitation attempts. |
| **Web‑application firewall (WAF)** – Write custom rules that filter the payload used in the proof‑of‑concept. | Provides a quick, reversible barrier without code changes. |
| **Regular monitoring and alerting** – Enable detailed logging, SIEM correlation, and real‑time alerts for suspicious activity on the application server. | Allows rapid incident response if the vulnerability is attempted. |
| **Patch‑level constraints** – If the flaw stems from an outdated library, update that library in a *test* environment and apply a “binary‑only” hot‑patch (e.g., using hot‑patching tools or DLL injection). | Provides a temporary fix without waiting for the vendor’s source‑code release. |

*Why it works*: These controls do not rely on the vendor’s cooperation; they can be implemented by the bank’s own security team, thereby lowering the probability or impact of a successful exploit while a long‑term solution is negotiated.

---

### 3. Legal / Contractual Leverage  

| Action | Expected effect |
|--------|-----------------|
| **Review the service‑level agreement (SLA) and security clauses** – Most contracts contain obligations to maintain “reasonable security” and to remediate known critical vulnerabilities within a defined period. | If the vendor is contractually bound, the bank can invoke breach provisions and demand remediation, possibly with penalties. |
| **Escalate to higher‑level management** – Involve procurement, legal, and executive leadership. | Increases business pressure on the vendor; the vendor may fear loss of the contract. |
| **Trigger “right to cure” clauses** – Some contracts permit the customer to fix the issue itself (or hire a third party) and bill the vendor. | Empowers the bank to apply a temporary patch or workaround directly, then seek reimbursement. |
| **Consider termination or switching vendors** – As a last resort, prepare an exit strategy. | Provides a strong negotiation lever that may expedite the vendor’s response. |

*Why it works*: Leveraging the contractual framework shifts the discussion from a technical problem to a business‑risk issue, often accelerating vendor action.

---

### 4. Bug‑Bounty / Incentive Programs  

- **Offer a monetary reward** (directly or through an established platform) for a reliable fix.  
- **Publicly announce the bounty** without disclosing technical details.  

*Why it works*: Financial incentives can motivate the vendor’s development team or an external security researcher to produce a patch quicker than a purely voluntary effort.

---

### 5. Community‑Based Disclosure (Private Vendor‑Only)  

If the vendor continues to ignore the issue after coordinated disclosure, the bank may:

1. **Share the vulnerability privately with trusted industry peers** (e.g., other banks, national CSIRTs).  
2. **Publish an anonymised advisory** that describes the *impact* and *mitigation steps* (e.g., “disable feature X”, “apply firewall rule Y”) without revealing the exact exploit.  

*Why it works*: This approach raises awareness among potential targets, prompting them to adopt the same mitigations, thereby shrinking the attacker’s exploitable ecosystem while still withholding the precise technical details that would enable exploitation.

---

## Synthesis  

In sum, the bank does **not** have to resort immediately to full public disclosure. A prudent, layered strategy would typically proceed as follows:

1. **Initiate coordinated disclosure** with a clear remediation deadline.  
2. **Deploy compensating controls** (network segmentation, WAF, IDS/IPS, logging) to protect the environment right away.  
3. **Exercise contractual rights** to compel the vendor to act, possibly invoking “right to cure”.  
4. **Offer an incentive** (bug‑bounty) to accelerate a patch.  
5. **If all else fails**, move to a limited, private advisory or, as a final step, full disclosure.

By combining these measures, the bank can **significantly lower the probability and impact of exploitation** while preserving the vendor relationship and adhering to ethical disclosure standards.
