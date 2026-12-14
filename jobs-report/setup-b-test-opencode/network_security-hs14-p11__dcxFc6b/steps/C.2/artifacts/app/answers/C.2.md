# Question C.2 (1 point)

## Alternative options to full disclosure for mitigating the critical vulnerability

When the external contractor is reluctant to patch a critical flaw in a business‑critical, customized application, the Information Security Officer (ISO) can pursue several **non‑public‑disclosure** mitigation strategies. Each option aims to **reduce the attack surface** or **limit the impact** while preserving the relationship with the vendor and complying with legal and regulatory obligations.

---
### 1. **Private coordinated disclosure (vendor‑only)**
| Step | Description |
|------|-------------|
| **a. Formal escalation** | Raise the issue through the contractual governance process (e.g., security‑incident escalation matrix, service‑level‑agreement (SLA) breach notice). Document the criticality, potential impact, and deadline for remediation. |
| **b. Offer assistance** | Provide the vendor with a *proof‑of‑concept* (PoC) and technical details under a non‑disclosure agreement (NDA). Offer to collaborate on a fix or a temporary workaround. |
| **c. Timeline & escalation** | Set a firm remediation deadline (e.g., 30 days) and threaten contractual remedies (penalties, right to terminate). |
| **Benefit** | Keeps the vulnerability confidential, reduces immediate exploit risk, and may compel the vendor to act without public pressure. |
| **Risk** | May still result in no fix if the vendor refuses; the bank remains exposed.

---
### 2. **Deploy temporary technical mitigations**
| Mitigation | How it works |
|-----------|--------------|
| **Network segmentation** | Isolate the vulnerable component behind firewalls or VLANs, allowing only trusted internal IPs and blocking inbound traffic from the Internet or untrusted zones. |
| **Application‑level input validation / WAF rules** | If the vulnerability is injection‑related, add a web‑application firewall (WAF) rule or input‑sanitisation layer that blocks the malicious payload pattern identified in the PoC. |
| **Runtime monitoring & IDS/IPS signatures** | Create custom signatures (e.g., Snort, Suricata) that detect exploit attempts based on the unique byte‑sequence of the PoC; alert the SOC to block the session immediately. |
| **Patch‑level work‑around** | If the flaw can be mitigated by configuration (e.g., disabling a vulnerable API, enforcing least‑privilege accounts), apply the configuration change across all affected hosts. |
| **Benefit** | Provides *immediate risk reduction* without requiring a vendor patch; can be rolled back once a permanent fix is available. |
| **Risk** | May be imperfect, increase operational overhead, or affect functionality; requires careful testing to avoid business disruption.

---
### 3. **Contractual and legal leverage**
| Action | Rationale |
|--------|-----------|
| **Invoke security‑related clauses** | Many contracts contain clauses obligating the vendor to remediate **high‑severity** security findings within a defined period. Cite these clauses to demand action. |
| **Threat of regulatory reporting** | Notify the vendor that, under FINMA and GDPR (Swiss data‑protection equivalents), the bank may need to **report** the vulnerability to regulators if not remedied promptly, which can have legal consequences for the vendor. |
| **Right to self‑remediate** | Include a clause that permits the bank to develop or commission its own fix if the vendor fails to act, and to charge the vendor for associated costs. |
| **Benefit** | Creates a *contractual incentive* and a documented basis for later recourse if the vendor remains uncooperative. |
| **Risk** | May strain the partnership and could lead to contract termination, affecting future support.

---\n### 4. **Engage a third‑party security firm**
- **Independent assessment**: Commission an accredited security consultancy to verify the vulnerability, develop a *trusted* mitigation (e.g., a custom patch or wrapper), and optionally negotiate with the vendor on the bank’s behalf.
- **Legal coverage**: A third‑party report can be used to demonstrate due diligence to regulators and insurers, reducing liability.
- **Benefit**: Obtains an *external* technical solution without public disclosure.
- **Risk**: Additional cost; the third‑party patch may be less maintainable than an upstream fix.

---
### 5. **Risk acceptance (with documented justification)**
If none of the above options are feasible (e.g., mitigation would break critical business processes), the ISO may **accept the residual risk** after:
1. Performing a **formal risk assessment** (likelihood × impact) and documenting the decision in the risk register.
2. Obtaining **senior‑management approval** and ensuring the board is aware.
3. Implementing **enhanced monitoring** (e.g., increased logging, anomaly detection) to detect any exploitation attempts.
- **Benefit**: Avoids unnecessary disruption when the likelihood of exploitation is deemed low.
- **Risk**: The bank remains exposed; acceptance must be justified and revisited regularly.

---
## Synthesis
The ISO should **first attempt private coordinated disclosure** combined with **technical mitigations**. If the vendor remains uncooperative, the ISO can **leverage contractual clauses** or **engage a third‑party** to develop a temporary patch. Full public disclosure is a last resort, used only when all other avenues have failed and the bank can demonstrate that the risk cannot be otherwise mitigated.

---
*Answer prepared for the university exam on Security Ecosystem, Evasion Modeling, Detection Failures and Endpoint Security.*