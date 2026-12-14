# Question C.2 – Mitigation Options (1 point)

**Prompt:** *Do you have options other than a full disclosure to mitigate the risk? Explain.*

---

## 1. Overview
When the external vendor is reluctant to release a fix for a critical vulnerability in a business‑critical custom application, the Information Security Officer must adopt **alternative risk‑mitigation strategies** that protect the bank while preserving confidentiality and regulatory compliance.  The following options are viable, each accompanied by a brief justification.

## 2. Alternative Mitigation Strategies

| # | Strategy | How it works | Advantages | Limitations |
|---|----------|--------------|------------|-------------|
| **2.1** | **Contractual pressure & Service‑Level‑Agreement (SLA) enforcement** | Invoke contractual clauses that require the vendor to remediate security defects within a defined time‑frame. Escalate to legal counsel and, if necessary, threaten termination or claim damages. | Leverages existing legal leverage; keeps the issue private; may prompt a timely patch. | Success depends on the strength of the contract; may strain the vendor relationship.
| **2.2** | **Internal temporary patch / compensating controls** | Develop an in‑house workaround (e.g., input validation, sandboxing, configuration changes) that mitigates the exploit without changing vendor code. Deploy the patch across the bank’s environment. | Immediate risk reduction; does not rely on vendor; can be rolled back. | Requires internal development resources; may be less robust than a vendor fix; must be maintained.
| **2.3** | **Network segmentation & access control** | Isolate the vulnerable application on a restricted subnet, enforce strict firewall rules, limit inbound/outbound traffic, and apply zero‑trust principles. Only trusted hosts and accounts may interact with the app. | Reduces the attack surface dramatically; no code change needed. | May impact business processes; improper segmentation can introduce new operational issues.
| **2.4** | **Application‑level security controls (WAF/IDS signatures)** | Deploy a Web‑Application Firewall (WAF) or Intrusion Detection System with signatures tuned to the known exploit pattern. Also enable anomaly‑based detection on the host. | Detects and blocks attempted exploitation in real time; can be updated quickly. | Requires accurate signatures; zero‑day may employ evasion techniques; false positives may affect availability.
| **2.5** | **Bug‑bounty or third‑party security audit** | Offer an incentive to the vendor or an independent security firm to investigate and produce a fix, possibly under a non‑disclosure agreement (NDA). | Engages expertise without public exposure; creates a documented remediation path. | May incur cost; depends on vendor’s willingness to cooperate.
| **2.6** | **Vendor‑supplied “patch‑in‑place” or configuration change** | Request the vendor to provide a limited, perhaps undocumented, mitigation (e.g., disable the vulnerable feature, apply a configuration hardening guide). | Often faster than a full code fix; minimally invasive. | May not fully eradicate the flaw; could impact functionality.
| **2.7** | **Regulatory / supervisory notification** | Inform the competent supervisory authority (FINMA) of the unresolved critical vulnerability. The regulator can apply pressure on the vendor and may grant a temporary exception if mitigations are in place. | Aligns with legal obligations; adds external accountability. | Disclosure to regulator is still a form of reporting but does not become public; may trigger audit.

## 3. Reasoned Selection for a Swiss Bank
1. **First step** – **Contractual enforcement** (2.1) is the most direct lever because the bank already has a legal relationship with the contractor.  A formal notice citing the specific clause can compel a fix.
2. **Parallel mitigation** – Deploy **network segmentation** (2.3) and **WAF/IDS signatures** (2.4) to immediately limit exploitability while the vendor works on a patch.
3. **If the vendor still delays** – Implement an **internal temporary patch** (2.2) or request a **configuration hardening** (2.6).  Document the workaround and test it thoroughly.
4. **Escalation** – Should all else fail, involve **regulatory authorities** (2.7) and consider a **coordinated disclosure** with the vendor under an NDA, rather than a public full disclosure.

## 4. Conclusion
Yes, numerous **non‑public** options exist to mitigate the risk of an unpatched critical vulnerability:
* legal/contractual pressure,
* internal compensating controls,
* network isolation and access restrictions,
* security‑device signatures,
* vendor‑focused temporary mitigations, and
* regulator‑mediated oversight.
These approaches protect the bank’s assets, satisfy regulatory duties, and avoid the adverse consequences of a full public disclosure while still moving the vendor toward a proper fix.
