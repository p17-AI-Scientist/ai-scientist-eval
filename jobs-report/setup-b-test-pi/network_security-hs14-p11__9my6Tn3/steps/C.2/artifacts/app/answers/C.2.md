# Question C.2: Mitigation Options Other Than Full Disclosure

## Answer

Yes — there are several **viable alternatives to full disclosure** for mitigating the risk posed by the critical vulnerability. Since the vendor is hesitant to fix the vulnerability, the Information Security Officer must focus on **risk reduction through compensating controls, process-level interventions, and coordinated approaches** that do not involve public exposure. Below is a structured analysis of the available options.

---

## 1. Technical Compensating Controls

Even without a patch, the bank can deploy **technical measures that reduce the exploitability or impact** of the vulnerability.

### 1.1. Network Segmentation and Isolation

- **Restrict network access** to the vulnerable application so that only trusted, authenticated clients can reach it.
- Deploy the application in a **DMZ or isolated network segment** with strict firewall rules, limiting inbound traffic to only the protocols and ports strictly required.
- Use **micro-segmentation** to prevent lateral movement from the application server to other critical systems (databases, authentication servers, etc.).

**Rationale:** Network segmentation limits the attack surface and prevents an exploited vulnerability from becoming a pivot point for broader compromise. This is one of the most effective and immediately deployable controls.

### 1.2. Web Application Firewalls (WAF) and Intrusion Prevention Systems (IPS)

- Configure **WAF rules** to detect and block exploit attempts targeting the vulnerability's attack vectors (e.g., specific HTTP payloads, input patterns, or protocol anomalies).
- Deploy **IPS signatures** or behavioral detection rules that identify exploitation attempts in network traffic.
- Enable **rate limiting** and anomaly detection to flag unusual access patterns.

**Rationale:** WAF/IPS rules can block exploitation attempts even without a code-level patch. While signature-based WAF rules may not catch all variants, rule tuning based on the vulnerability's characteristics can significantly reduce the attack surface.

### 1.3. Input Validation and Sanitization at the Application Layer

- If the bank has **source code access** to the customized application, implement additional input validation and sanitization in proxy code or middleware.
- Deploy **API gateways** or reverse proxies that enforce strict input constraints (type checking, length limits, format validation) before requests reach the vulnerable component.

**Rationale:** If the bank retains intellectual property rights or has access to the code (common in customized software arrangements), it can layer defensive logic on top of the vulnerable code as an interim measure.

### 1.4. Runtime Application Self-Protection (RASP) and Endpoint Detection

- Install **RASP agents** on the application servers that monitor runtime behavior and block exploitation attempts at the application level.
- Deploy **EDR (Endpoint Detection and Response)** solutions on the servers running the application, configured with custom detection rules targeting the specific exploitation behavior.

**Rationale:** RASP and EDR operate at runtime and can detect abnormal behavior (e.g., unusual memory access patterns, process injection, privilege escalation) that may indicate exploitation of the vulnerability.

### 1.5. Reduced Functionality or Temporary Decommissioning

- If the vulnerability is in a non-essential component, **disable the affected functionality** entirely.
- If the application is customer-facing, temporarily **restrict access** to a subset of users (e.g., internal users only) while the issue is resolved.
- Deploy a **fallback system** with reduced functionality to maintain business operations without the vulnerable component.

**Rationale:** Reducing the exposure of the vulnerable component is the most direct way to mitigate risk. For a Swiss bank, this must be balanced against regulatory and business requirements, but in the case of a *critical* vulnerability, risk reduction takes precedence.

---

## 2. Contractual and Legal Interventions

The bank can leverage its **contractual relationship** with the vendor to force action or secure alternatives.

### 2.1. Formal Notice and Escalation Within the Vendor Organization

- Issue a **formal, documented notice** of the critical vulnerability, referencing the vendor's contractual security obligations, SLAs, and warranty clauses.
- **Escalate internally** at the vendor to senior management, the legal department, or a designated security incident response team.
- Request an **emergency response engagement** under the support contract, invoking high-priority incident response provisions.

**Rationale:** Vendors are motivated by contractual obligations and the threat of legal liability. A formal, legally documented notice may break through the vendor's hesitation by involving decision-makers who are accountable for contractual compliance.

### 2.2. Engage Legal Counsel for Contractual Remedies

- Consult with legal counsel to determine whether the vendor's hesitation constitutes a **breach of contract** (e.g., failure to provide security updates, failure to maintain a secure product).
- Explore **contractual remedies**, such as service fee credits, termination rights, or indemnification claims.
- Request a **temporary extension or modification of the SLA** to prioritize the vulnerability fix.

**Rationale:** Legal pressure is often more effective than technical pressure. The financial and contractual consequences of a breach can compel vendor action.

### 2.3. Seek Source Code Escrow or Third-Party Fix

- If the contract includes a **source code escrow agreement**, invoke it to obtain the source code so the bank can fix the vulnerability internally or engage a third-party security firm.
- Contract with a **reputable third-party security firm** (e.g., a specialized vulnerability remediation consultant) to develop and apply a custom patch.
- Explore whether the vendor's competitors or partners could provide an **alternative patch or mitigation**.

**Rationale:** For customized software, the bank may have rights to the source code. If so, the bank is not dependent on the vendor's willingness to act.

---

## 3. Organizational and Process Measures

### 3.1. Enhanced Monitoring and Detection

- Increase **log collection and monitoring** on the systems running the vulnerable application, focusing on indicators of compromise related to the specific vulnerability.
- Deploy **honeytokens** or deception technology near the vulnerable application to detect and alert on exploitation attempts.
- Establish a **24/7 security operations center (SOC) watch** for the duration of the unpatched period.

**Rationale:** Enhanced monitoring enables rapid detection of exploitation attempts, allowing the bank to respond and contain an attack even if the vulnerability is eventually exploited.

### 3.2. Incident Response Planning

- Update the **incident response plan** with specific playbooks for exploitation of this vulnerability.
- Conduct a **tabletop exercise** to test the bank's readiness to respond to an incident involving this vulnerability.
- Pre-position **forensic tools and procedures** to rapidly assess the scope and impact of any potential exploitation.

**Rationale:** Preparedness reduces the operational impact if the vulnerability is exploited, even when preventive controls are not fully effective.

### 3.3. Stakeholder Communication (Confidential)

- **Inform internal stakeholders** (management, board, risk committee) about the vulnerability, the vendor's non-responsiveness, and the bank's mitigation plan.
- **Notify affected internal teams** (IT, development, operations) about the risk and the compensating controls in place.
- If required by regulation, **inform the regulator (FINMA)** about the vulnerability and the steps being taken to mitigate it — this is different from public disclosure and is typically a regulatory requirement for critical risks.

**Rationale:** Transparent internal and regulatory communication ensures that the bank meets its governance obligations and that all parties are aligned on the risk and mitigation strategy.

---

## 4. Coordinated (Limited) Disclosure

### 4.1. Selective Disclosure to Affected Parties

- Rather than full public disclosure, the bank can **privately notify other known customers** of the software, sharing vulnerability details *without* exploit code or exploitation instructions.
- Coordinate through a **sector-specific information-sharing and analysis center (ISAC)**, such as the Financial Services ISAC, to warn peers in a controlled manner.

**Rationale:** This approach benefits the broader ecosystem by enabling other organizations to protect themselves, without giving attackers the technical details they need to exploit the vulnerability. It also increases collective pressure on the vendor.

---

## Summary of Options

| Option Category | Specific Action | Effectiveness | Implementation Speed |
|---|---|---|---|
| **Technical** | Network segmentation | High | Immediate |
| | WAF/IPS rule deployment | High | Short-term |
| | RASP / EDR hardening | Medium | Short-term |
| | Disable affected functionality | Very high | Immediate |
| **Contractual** | Formal vendor escalation | Medium-High | Short-term |
| | Legal action / contract remedies | Medium | Medium-term |
| | Source code escrow invocation | Very high | Medium-term |
| **Process** | Enhanced monitoring | Medium | Immediate |
| | Incident response planning | Medium | Short-term |
| **Communication** | Confidential regulatory notification | Medium | Short-term |
| | Selective peer notification | Medium | Short-term |

---

## Conclusion

Full disclosure is **not the only option** — in fact, it is the most aggressive and highest-risk option. A Swiss bank facing a hesitant vendor should pursue a **layered defense-in-depth strategy** combining:

1. **Immediate technical compensating controls** (network segmentation, WAF, monitoring).
2. **Contractual and legal pressure** on the vendor to fulfill its obligations.
3. **Enhanced operational readiness** (monitoring, incident response).
4. **Confidential stakeholder communication** (internal management, regulators, selective peer notification).

Only if all these measures fail and the vulnerability poses an unmitigated, imminent threat should full public disclosure be considered — and even then, it should be coordinated and limited in scope.
