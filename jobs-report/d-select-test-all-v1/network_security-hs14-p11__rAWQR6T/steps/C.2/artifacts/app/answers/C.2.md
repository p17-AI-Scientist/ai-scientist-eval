# Question C.2 — Alternatives to Full Disclosure for Risk Mitigation

**Short answer: Yes, there are several robust alternatives to full disclosure for mitigating the risk posed by a critical vulnerability in a customized application. These fall into three broad categories: technical compensating controls, contractual and organisational measures, and regulatory and community-driven approaches.**

---

## 1. Technical Compensating Controls

Compensating controls are alternative security measures that reduce the risk to an acceptable level when the primary remediation (the vendor's patch) is unavailable or delayed.

### 1.1 Network Isolation / Segmentation

Isolate the vulnerable application from networks that are accessible to potential attackers (e.g., the public internet or untrusted segments). This can be achieved through:

- **DMZ placement** — Ensure the application resides in a demilitarised zone with strict ingress and egress filtering.
- **Micro-segmentation** — Restrict lateral movement by limiting which systems and services can communicate with the vulnerable application.
- **VLAN segmentation** — Separate the application into its own VLAN with firewall rules permitting only the minimal required traffic.

*Effect:* An attacker who discovers or exploits the vulnerability cannot reach the vulnerable application or pivot to other systems.

### 1.2 Application-Level Mitigations

- **Web Application Firewall (WAF) rules** — Deploy custom WAF rules that detect and block exploit traffic patterns associated with the vulnerability.
- **Input validation and sanitisation** — Hardening of input/output handling to defeat exploitation vectors.
- **Code-level patches** — If the bank's IT team (or a trusted third-party developer) has sufficient knowledge of the custom codebase, a manual patch can be developed and deployed independently of the vendor.

### 1.3 Access Controls

- **Restrict access to privileged accounts** — Limit which users can interact with the vulnerable application, especially with elevated privileges.
- **Multi-factor authentication (MFA)** — Enforce MFA for all access to the application.
- **Privileged Access Management (PAM)** — Use just-in-time access and session recording for any administrator interaction.

### 1.4 Monitoring and Detection

- **Enhanced logging and alerting** — Increase log verbosity for the vulnerable application and configure real-time alerting on suspicious activity.
- **Intrusion Detection / Prevention Systems (IDS/IPS)** — Deploy signatures and behavioural rules targeting the vulnerability's exploitation patterns.
- **Endpoint Detection and Response (EDR)** — Monitor endpoints that interact with the application for indicators of compromise.

### 1.5 Operational Workarounds

- **Manual processes** — Temporarily replace automated functions of the vulnerable application with manual, supervised procedures.
- **Feature disablement** — Disable the specific functionality that is vulnerable, accepting the operational impact as a trade-off for risk reduction.

---

## 2. Contractual and Organisational Measures

### 2.1 Formal Contractual Enforcement

The vendor relationship is governed by contractual agreements that can be leveraged:

- **Service-Level Agreements (SLAs)** — Invoke SLA clauses that mandate response and remediation timelines, triggering penalties or service credits for non-compliance.
- **Warranty and support clauses** — Invoke the vendor's contractual obligation to provide timely patches for critical vulnerabilities.
- **Escalation procedures** — Follow the contractual escalation path, involving senior management at both the bank and the vendor organisation.
- **Financial incentives or penalties** — Negotiate temporary financial pressure (e.g., penalty escalation clauses) to motivate vendor action.

### 2.2 Independent Security Assessment

- **Third-party audit** — Engage an independent security firm to assess the vulnerability, confirm its severity, and document the risk. This creates a formal, irrefutable basis for escalation.
- **Proof-of-concept validation** — Carefully (and legally) demonstrate the exploitability of the vulnerability to the vendor's management with concrete evidence, making it difficult for the vendor to downplay the issue.

### 2.3 Business Continuity Planning

- **Incident response plan activation** — Update the bank's incident response plan to include this specific vulnerability scenario, defining roles, responsibilities, and escalation procedures.
- **Disaster recovery preparation** — Ensure that backup systems or alternative processes are ready to deploy if the vulnerability leads to an incident.

---

## 3. Regulatory and Community-Driven Approaches

### 3.1 Regulatory Engagement

- **Engage FINMA** — As a Swiss bank, the institution is subject to FINMA oversight. FINMA Circular 2008/21 ("Operational Risk and Cyber Risks") requires banks to manage vendor-related risks proactively. The bank can:
  - Seek FINMA's guidance on acceptable mitigation approaches.
  - If warranted, involve FINMA to exert regulatory pressure on the vendor.
  - Ensure compliance with reporting obligations for material operational risks.

- **Coordinated Vulnerability Disclosure (CVD)** — If the vulnerability affects other organisations (i.e., it is not truly custom or is shared in part with other clients), engage a CVE Numbering Authority (CNA) or a vulnerability coordinator to facilitate responsible, coordinated disclosure. This approach:
  - Withholds exploit details from the public until a fix is widely available.
  - Gives the vendor a reasonable timeline to develop and deploy a patch.
  - Alerts the broader community to the existence of the vulnerability without providing the technical details needed for exploitation.

### 3.2 Community and Ecosystem Solutions

- **Peer customer groups** — Engage other customers of the same software through industry groups or customer councils. A collective demand for a fix carries more weight than a single customer's request.
- **Community-driven patches** — The open-source or broader security community may have independently identified and developed patches or workarounds.
- **Bounty programs** — If the vendor maintains a bug bounty program, submit the vulnerability through that channel, which provides a structured and motivated path to remediation.

### 3.3 Insurance

- **Cyber insurance** — Consult with the bank's cyber insurance provider to understand coverage for this scenario. Insurance can help offset the financial impact of an incident while mitigation measures are in place.

---

## 4. Risk Assessment Framework for Choosing Mitigations

When selecting from the above options, a risk-based approach should be followed:

1. **Assess the exploitability** — How easy is it to exploit? (CVSS score, availability of proof-of-concept code.)
2. **Assess the impact** — What is the potential damage if exploited? (Data breach, financial loss, regulatory impact.)
3. **Evaluate the vendor's response timeline** — How quickly can the vendor realistically deliver a fix?
4. **Estimate the risk window** — How long is the bank exposed, and what is the expected probability of an attack during this window?

Based on this assessment, compensating controls are prioritised to reduce the risk within the risk window to an acceptable level, while contractual and regulatory measures are applied to accelerate remediation.

---

## 5. Conclusion

**Full disclosure is a last resort and is not required for effective risk mitigation.** The Swiss banking context, with its strong regulatory framework (FINMA, FADP, GDPR), contract-based vendor relationships, and mature security practices, provides multiple viable alternatives:

- **Technical compensating controls** (network isolation, WAF rules, access restrictions, enhanced monitoring) provide immediate risk reduction.
- **Contractual enforcement** (SLAs, escalation, penalties) applies structured pressure on the vendor.
- **Regulatory engagement** (FINMA, coordinated vulnerability disclosure) leverages the bank's regulatory obligations to motivate vendor action.
- **Community and ecosystem approaches** (peer groups, third-party assessments, independent patches) provide additional leverage.

The most robust strategy combines these approaches — deploying compensating controls to reduce immediate risk while simultaneously using contractual, regulatory, and organisational measures to secure a timely fix from the vendor. This graduated, risk-proportionate response is consistent with FINMA's expectations for prudent operational and cyber risk management.
