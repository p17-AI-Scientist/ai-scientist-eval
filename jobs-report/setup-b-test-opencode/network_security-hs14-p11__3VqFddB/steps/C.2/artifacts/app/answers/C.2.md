# Question C.2 — Alternative Options to Mitigate the Risk (Without Full Disclosure)

## Short Answer

Yes — there are multiple effective options short of full disclosure. These can be grouped into **technical mitigations**, **contractual and legal measures**, **regulatory engagement**, and **strategic alternatives**. A layered, defense-in-depth approach combining several of these options is the most prudent course of action for the CISO.

---

## 1. Technical Mitigations (Compensating Controls)

The most immediate and effective way to reduce risk without patching the application is to deploy **compensating controls** that make exploitation of the vulnerability significantly harder or practically impossible.

### 1.1 Network-Level Controls

- **Network segmentation:** Isolate the application on a dedicated VLAN or subnet with strictly controlled access. Apply micro-segmentation so that even if an attacker exploits the vulnerability, lateral movement is blocked.
- **Firewall rules and IPS/IDS signatures:** Create explicit ingress/egress rules limiting communication to only what is required. Deploy Intrusion Prevention System rules that match the known attack pattern (e.g., specific HTTP headers, buffer overflow signatures, or abnormal request structures).
- **Web Application Firewall (WAF):** If the vulnerability is in a web-based application, a WAF can block exploit payloads, sanitize inputs, enforce strict request schemas, and rate-limit suspicious traffic.
- **Application-layer gateways:** Use a reverse proxy or API gateway to validate and filter all requests before they reach the vulnerable application.

### 1.2 Host-Level Controls

- **Endpoint Detection and Response (EDR):** Deploy EDR agents on the servers hosting the application with custom detection rules targeting the vulnerability's attack indicators.
- **Application whitelisting:** Restrict execution to only authorized binaries and scripts, preventing the attacker from executing arbitrary code even if the exploit succeeds.
- **Privilege separation:** Run the application under a least-privilege account with minimal permissions. If exploited, the attacker's access is limited.
- **File Integrity Monitoring (FIM):** Monitor critical system files for unauthorized modifications that may indicate post-exploitation activity.

### 1.3 Access-Level Controls

- **Multi-factor authentication (MFA):** If the vulnerability enables unauthorized access, MFA adds a layer that an attacker must bypass.
- **Role-based access control (RBAC):** Enforce strict least-privilege access policies so that even a compromised account has minimal permissions.
- **Zero-trust architecture:** Require continuous authentication and authorization for every request, even from within the network perimeter.

### 1.4 Monitoring and Detection

- **Enhanced logging and SIEM correlation:** Increase log verbosity on the application and its infrastructure. Create SIEM alert rules for anomalous behavior patterns consistent with exploitation attempts.
- **Threat hunting:** Proactively search for indicators of compromise (IOCs) related to the vulnerability, using the exploit code (if available) to generate YARA rules or behavioral detection profiles.
- **Bug bounty / controlled disclosure to security researchers:** Engage trusted external security researchers under an authorized bug bounty program to help develop detection signatures and validate mitigations — without making the vulnerability public.

---

## 2. Contractual and Legal Measures

### 2.1 Formal Escalation Within the Vendor Relationship

- **Issue a formal breach notice:** Document the vulnerability and the vendor's failure to respond within the contractual response-time SLA. This creates a paper trail for legal escalation.
- **Invoke warranty and support obligations:** Most vendor contracts include security support clauses. Demand a remediation plan with a binding timeline.
- **Escalate to the vendor's management:** Engage the vendor's executive leadership or customer success team to create internal pressure for a response.
- **Negotiate a remediation addendum:** Propose a short-term agreement where the vendor commits to a fix timeline, with financial penalties for non-compliance.

### 2.2 Contractual Remedies

- **Contract termination for cause:** If the contract allows termination due to failure to provide critical security patches, initiate termination and seek transition support.
- **Penalties and service credits:** Invoke contractual penalty clauses for non-delivery of agreed-upon security patches.
- **Escrow release:** If the source code is held in escrow (a common provision in enterprise software contracts), activate the escrow clause upon vendor default to enable an internal or third-party fix.

### 2.3 Legal Action

- **Litigation:** Sue the vendor for breach of contract, negligence, or failure to meet agreed-upon security standards.
- **Arbitration:** If the contract includes an arbitration clause, initiate proceedings for a binding resolution.
- **Seek injunctive relief:** Request a court order compelling the vendor to deliver a patch.

---

## 3. Regulatory Engagement

### 3.1 Involvement of FINMA

- **Notify FINMA of the situation:** The Swiss Financial Market Supervisory Authority expects banks to demonstrate proactive risk management. While FINMA may not intervene directly in a vendor dispute, notifying them demonstrates the bank's due diligence and may result in regulatory guidance or pressure on the vendor.
- **Request regulatory intervention:** FINMA can issue a supervisory directive or require the bank to present a remediation plan, which indirectly pressures the vendor to respond.

### 3.2 Information Sharing with Regulated Peers

- **Share (under embargo) with trusted peers:** Through industry information-sharing groups (e.g., Swiss banking sector ISACs), share anonymized vulnerability details with other banks using the same application. This creates collective pressure on the vendor and may reveal workarounds from other organizations.
- **Coordinate with other affected entities:** If other organizations are affected, a joint approach (e.g., a multi-customer escalation) carries far more weight than a single-customer complaint.

---

## 4. Strategic Alternatives

### 4.1 Source Code Escrow Activation

If the contract includes an **source code escrow** arrangement (common for customized business-critical applications):

1. **Trigger the escrow clause** due to the vendor's failure to provide critical security patches.
2. **Access the source code** and either:
   - Fix the vulnerability internally with an in-house development team.
   - Contract a third-party security firm to apply the patch.
3. **Maintain an independent build pipeline** to ensure future patches can be applied without vendor dependence.

### 4.2 Third-Party Remediation

- **Hire an independent security firm** to develop a patch or workaround. Firms like Cure53, Positive Technologies, or specialized embedded-security firms can analyze the application and deliver a fix.
- **Contract a different vendor** to maintain and patch the application going forward, effectively transitioning away from the current supplier.

### 4.3 Application Migration

- **Evaluate alternative products:** Assess whether other customized-application vendors or off-the-shelf alternatives can replace the current solution with equal or better functionality.
- **Plan a phased migration:** Begin a structured migration plan to replace the vulnerable application, prioritizing the most critical modules. This is a longer-term solution but addresses the root cause of vendor dependence.
- **Consider an in-house rewrite:** If the vendor relationship is irreparable, evaluate building the application internally. This eliminates third-party risk entirely but requires significant investment.

### 4.4 Insurance

- **Cyber insurance notification:** Notify the cyber insurance provider of the known critical vulnerability. Depending on the policy, the insurer may cover:
  - Emergency remediation costs (third-party patching).
  - Incident response if the vulnerability is exploited.
  - Legal fees for vendor disputes.
- **Leverage insurer expertise:** Many cyber insurers have incident response teams and vendor management resources that can assist in the remediation effort.

---

## 5. Incident Response Preparedness

### 5.1 Pre-Exploitation Readiness

- **Update the incident response plan (IRP):** Incorporate scenarios for exploitation of this specific vulnerability.
- **Conduct tabletop exercises:** Simulate a breach via this vulnerability to test detection, response, and recovery procedures.
- **Prepare forensic capabilities:** Ensure that disk, memory, and network forensics tools are ready to investigate any exploitation attempts.
- **Establish communication protocols:** Prepare internal and external communication templates for stakeholders, regulators, and potentially affected customers.

### 5.2 Vulnerability-Specific Response Playbook

Develop a **vulnerability-specific response playbook** that details:

- Exact exploitation conditions (what triggers the vulnerability).
- Immediate containment steps (which services to shut down, what traffic to block).
- Detection indicators (log patterns, network anomalies, file changes).
- Escalation procedures (who to notify, when to involve law enforcement).

---

## 6. Recommended Multi-Layered Action Plan

The CISO should implement a **defense-in-depth strategy** combining the above options:

| Timeline | Action | Expected Impact |
|---|---|---|
| **Immediate (0–48 hours)** | Deploy WAF rules, network segmentation, IPS signatures | High — blocks most exploitation attempts |
| **Short-term (1–2 weeks)** | Escalate formally to vendor management; engage FINMA; activate source code escrow | Medium — creates pressure for vendor response |
| **Medium-term (1–3 months)** | Hire third-party firm for patching; evaluate alternative vendors | High — eliminates or reduces vendor dependence |
| **Long-term (3–12 months)** | Migrate to alternative solution or in-house development | High — structural risk elimination |

---

## Conclusion

Full disclosure is **not the only option** — and in fact, it is often the *worst* option for a highly regulated industry like banking. A comprehensive suite of technical compensating controls, contractual escalation, regulatory engagement, source code escrow activation, third-party remediation, and strategic migration planning provides **far more effective and less risky mitigation**. The key principle is **defense in depth**: no single control is perfect, but a layered combination of network, host, application, procedural, and strategic controls can reduce the residual risk to an acceptable level while buying time for a permanent resolution.
