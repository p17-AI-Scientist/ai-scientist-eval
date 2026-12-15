# Question C.2 – Mitigation Options other than Full Disclosure

**Answer:**  Yes, there are several effective options to mitigate the risk posed by the critical vulnerability without resorting to a full public disclosure.  These options can be grouped into **technical controls**, **contractual/mechanical measures**, and **co‑ordinated disclosure processes**.  Each option is explained below with the rationale for its suitability in the context of a Swiss bank handling a business‑critical, vendor‑supplied custom application.

---

## 1. Technical Mitigations (Immediate Risk Reduction)

| Mitigation | Description | How it reduces risk |
|------------|-------------|--------------------|
| **Network Segmentation** | Isolate the vulnerable component behind firewalls or VLANs, restrict inbound/outbound traffic to only what is strictly required. | Limits the attacker’s ability to reach the vulnerable service from external networks and reduces lateral movement within the internal network.
| **Application‑level Hardening** | Disable or restrict the vulnerable functionality (e.g., turn off a risky API endpoint, enforce stricter input validation, enforce rate‑limiting). | Reduces the attack surface by removing the exploitable code path or making exploitation harder.
| **Patch‑level Work‑arounds** | If the vendor provides a non‑security‑related update or source code change that mitigates the flaw (e.g., a configuration flag), apply it immediately. | Provides a temporary fix that can be rolled back if needed, buying time for a permanent vendor patch.
| **Web‑Application Firewall (WAF) Rules** | Deploy custom signatures that detect and block exploitation attempts (e.g., specific payload patterns). | Blocks known exploit vectors while the underlying bug remains unfixed.
| **Enhanced Monitoring & Logging** | Enable detailed audit logs, IDS/IPS alerts, and anomaly detection focused on the vulnerable component. | Early detection of attempted exploitation enables rapid incident response.
| **Privilege Reduction** | Run the application with the least privileges required, separate service accounts, and limit file system/database rights. | Even if an attacker exploits the vulnerability, the impact is constrained by reduced privileges.

These controls can be instituted **within hours** and do not require vendor cooperation.

---

## 2. Contractual and Organizational Measures

1. **Invoke Service‑Level Agreements (SLAs)** – Most contracts include a clause for “critical vulnerability remediation” with defined time‑frames (e.g., 30 days).  Formally invoke this clause and request a compliance report.
2. **Escalate via Vendor Management** – Raise the issue to senior vendor management or the account executive, emphasizing regulatory and reputational consequences for the bank.
3. **Apply Contractual Penalties** – If the vendor fails to meet the remediation deadline, enforce penalties (financial credits, service credits) stipulated in the contract.
4. **Right to Terminate / Source Replacement** – If the vendor remains uncooperative, exercise the contractual right to terminate the relationship and transition to an alternative solution, possibly using a third‑party audit firm to assess the replacement.
5. **Involve Legal & Compliance Early** – Document the vulnerability, the mitigation steps taken, and the communication with the vendor.  This creates a paper trail that satisfies FINMA and data‑protection authorities.

---

## 3. Coordinated (Responsible) Disclosure without Full Public Release

| Step | Action | Expected Outcome |
|------|--------|------------------|
| **a. Private Vendor Notification** | Send a detailed, confidential report (proof‑of‑concept, risk rating, remediation deadline). | Gives the vendor the chance to fix the issue privately.
| **b. Third‑Party Advisory** | If the vendor is unresponsive, involve a neutral security assessor (e.g., CERT, a reputable consultancy) to validate the finding and issue a **restricted advisory** to the bank’s regulators and key internal stakeholders. | Provides external validation and pressure without revealing details to the public.
| **c. Limited Public Advisory (After Fix)** | Once a fix is deployed (or a reasonable mitigation window has passed, typically 90 days), publish an advisory that describes the issue abstractly (e.g., “a remote code execution vulnerability in component X was addressed”) without technical exploitation details. | Satisfies transparency obligations while keeping the exploit details confidential.

This staged approach aligns with **ISO/IEC 29147**, **CERT** guidelines, and FINMA’s expectation for “controlled disclosure”.

---

## 4. Risk Acceptance (Last Resort)

If none of the above measures are feasible (e.g., vendor lock‑in, prohibitive cost of mitigation, or the vulnerability is deemed low‑impact after a thorough risk assessment), the bank may formally **accept the residual risk** after documenting:

- The risk‑impact analysis (financial, reputational, legal).
- The justification for acceptance (e.g., no feasible mitigation).
- The approval from senior management and the risk‑management committee.

Risk acceptance does **not** preclude the bank from continuing to seek a vendor fix, but it provides a defensible position should regulators inquire.

---

## 5. Summary

While a full public disclosure is generally unsuitable for a Swiss bank dealing with a critical vulnerability in a vendor‑supplied, business‑critical system, a combination of **technical hardening**, **contractual enforcement**, **co‑ordinated private disclosure**, and (if necessary) **risk acceptance** offers a robust mitigation strategy.  These alternatives protect the bank’s legal obligations, regulatory compliance, and operational continuity while still pressuring the vendor to remediate the flaw.

---

*Prepared by the Information Security Officer – Swiss bank*