# Question C.2 — Mitigation Options Beyond Full Disclosure

## Introduction

When full public disclosure is ruled out — as it should be for a Swiss bank operating a business-critical customized application with a known critical vulnerability — the Information Security Officer still has **multiple layers of mitigation options** available. These range from immediate technical compensating controls to contractual, regulatory, and strategic measures. The key principle is **defense in depth**: no single mitigation is sufficient, but layered approaches can reduce the effective risk to an acceptable level while the vendor resolves the underlying flaw.

Below are the principal options, organized by category, with reasoning for each.

---

## 1. Compensating Technical Controls

### 1.1 Network Segmentation and Isolation

The most effective immediate mitigation is to **reduce the attack surface** by isolating the vulnerable application:

- **Place the application in a demilitarized zone (DMZ)** or a dedicated security zone with strict egress and ingress controls.
- **Restrict source IPs** — only allow connections from known, trusted client systems or internal services. Use firewall rules (stateful packet inspection, micro-segmentation) to block all unauthorized access.
- **Implement a reverse proxy** or API gateway in front of the application. The proxy can enforce authentication, rate limiting, request filtering, and payload inspection before traffic reaches the vulnerable backend.
- **Isolate the application from critical internal networks** (e.g., core banking systems, customer databases, network management) so that even if the application is compromised, lateral movement is blocked.

**Why this works:** Many exploit techniques rely on direct network access from the internet or from untrusted network segments. Tight segmentation raises the barrier for attackers, forcing them to first compromise an intermediate system — a significantly harder goal. For a customized internal application, this is often straightforward to implement.

### 1.2 Web Application Firewalls (WAF) and Intrusion Prevention Systems (IPS)

- Deploy a **WAF** tuned with rulesets targeting the specific vulnerability class (e.g., if it is a buffer overflow, SQL injection, or deserialization flaw, WAF signatures can be written to block the malicious payloads).
- Configure **IPS/IDS signatures** based on vulnerability details. Even without a vendor patch, the exploit pattern can often be identified and blocked.
- Enable **behavioral anomaly detection** — monitor for unusual patterns such as unexpected privilege changes, data exfiltration attempts, or anomalous outbound connections originating from the application server.

**Why this works:** WAFs and IPS systems inspect traffic in real time and can drop malicious requests before they reach the vulnerable code. While WAF signatures can be bypassed with sophisticated exploits, they are effective against automated scanning tools and common exploitation techniques, reducing the blast radius.

### 1.3 Host-Based Hardening and Runtime Protection

- Enable or configure **Application Whitelisting** (e.g., AppLocker, SELinux, or mandatory access control policies) so that only approved executables and scripts can run on the vulnerable application's host.
- Deploy **Endpoint Detection and Response (EDR)** agents with custom detection rules tuned for the exploit chain. This enables runtime detection of exploit behavior (e.g., memory corruption attempts, shellcode execution, privilege escalation).
- Disable unnecessary services, features, and integrations on the host system to reduce potential pivot points.
- Ensure **operating system hardening** is current (even if the application itself is not patched, the underlying OS should have its own patches applied).

**Why this works:** Even if an attacker bypasses network controls, host-level defenses can detect and block the exploit execution or post-exploitation activities. Runtime protection detects the *behavior* of the exploit rather than its signature, making it effective against known vulnerability classes.

### 1.4 Enhanced Monitoring and Log Correlation

- Increase the **logging verbosity** of the vulnerable application to capture detailed audit trails of all operations, including failed authentication attempts, unusual API calls, and data access patterns.
- Feed logs into a **SIEM (Security Information and Event Management)** system with custom correlation rules designed to detect exploitation attempts or compromise indicators.
- Establish **baseline behavior profiles** for normal application operation; deviations (e.g., unusual data access, unexpected outbound connections, abnormal transaction volumes) trigger automated alerts.

**Why this works:** Enhanced monitoring does not prevent an exploit, but it enables **rapid detection and containment** — reducing the dwell time and the damage if an attacker does get in. For a bank, early detection can mean the difference between a contained incident and a catastrophic breach.

---

## 2. Contractual and Vendor Management Actions

### 2.1 Enforce Contractual Obligations

The bank should invoke the contractual relationship to pressure the vendor:

- **Formal written notice** of the vulnerability, citing specific security obligations in the service agreement or software development contract.
- **Invoke contractual penalties or SLA breaches** — most vendor contracts for business-critical software include security requirements with defined response timelines and remediation obligations.
- **Demand a remediation plan with a defined timeline** — the vendor must provide a structured patch development schedule, regular progress updates, and interim mitigations.
- **Threaten contract termination or financial penalties** — if the vendor is in breach of its security obligations, the bank can exercise its contractual rights to withhold payment, impose penalties, or terminate the relationship.

**Why this works:** For a contractor, the commercial relationship is the primary leverage. A bank that is a significant customer holds substantial negotiating power, especially when the vendor's liability for data breaches or service failures is at stake.

### 2.2 Require a Temporary Interim Fix or Workaround

If a full patch will take time, the bank can require the vendor to deliver:

- A **configuration-based workaround** (e.g., disabling the vulnerable component, applying a configuration change that neutralizes the flaw without modifying source code).
- A **partial patch or hotfix** that addresses the specific vulnerability class even if it does not fully resolve the underlying code issue.
- **Source code escrow access** — if the contract includes source code escrow clauses and a critical security emergency exists, the bank may be entitled to access the source code to develop its own patch or engage a third party to do so.

**Why this works:** Interim fixes buy time while the vendor develops a full solution. They represent a practical middle ground between doing nothing and requiring a complete rewrite of the application.

### 2.3 Engage a Third-Party Auditor or Security Consultant

- Commission an **independent security assessment** of the vendor's remediation plan to ensure it is technically sound.
- Use the third-party findings to **strengthen the bank's position** in negotiations with the vendor and to provide evidence to regulators if needed.

---

## 3. Operational and Process Measures

### 3.1 Incident Response Readiness

- **Update the incident response (IR) plan** to include specific playbooks for exploitation of this vulnerability.
- Conduct **tabletop exercises** simulating a breach through this vulnerability to test detection, response, and recovery capabilities.
- Ensure **forensic readiness** — maintain disk images, memory snapshots, and log retention policies that enable rapid investigation if exploitation is detected.

**Why this works:** Even with the best preventive controls, no defense is perfect. IR readiness reduces the impact of a successful breach and accelerates recovery.

### 3.2 Temporary Reduction of Application Functionality

If the vulnerability can be neutralized by disabling specific features:

- **Disable or decommission the vulnerable functionality** temporarily, even if it impacts business operations. For example, if a report generation module is vulnerable, it can be turned off while the patch is developed.
- Implement **manual workarounds** for affected business processes.

**Why this works:** This is the most direct form of risk mitigation — if the vulnerable component is not used, it cannot be exploited. The trade-off is operational disruption, but for a bank, security takes precedence over convenience.

### 3.3 Increased Security Awareness and Phishing Defense

- Since many vulnerability exploits are delivered via social engineering (phishing, malicious attachments), **increase user awareness training** to reduce the risk of initial compromise vectors.
- Enhance **email security controls** (DMARC, DKIM, SPF enforcement, advanced malware scanning) to block exploit delivery.

**Why this works:** Many exploitation chains begin with a user clicking a malicious link or opening a compromised file. Hardening the initial access vector raises the cost for attackers.

---

## 4. Strategic and Organizational Alternatives

### 4.1 Alternative Vendor or Source Code Remediation

- If the vendor remains unresponsive, the bank can engage **a different development firm or the vendor's competitors** to develop an independent patch — especially if source code is available under the contract.
- Consider whether the business function provided by the vulnerable application can be **replaced with an alternative solution** from a different vendor, or whether a **build-vs.-buy decision** should be revisited.

### 4.2 Insurance and Financial Risk Transfer

- Notify the **cyber insurance provider** of the known vulnerability and the mitigation measures in place.
- Ensure the incident is documented for potential **insurance claims** if a breach occurs, while being mindful that insurers may require specific remediation actions.

### 4.3 Regulator Engagement (Non-Public)

- Consult with **FINMA or a trusted regulatory advisor** to confirm that the bank's mitigation strategy meets regulatory expectations.
- Obtain regulatory guidance on acceptable response timelines and documentation requirements.
- This is **not public disclosure** — it is a confidential regulatory consultation that can provide both guidance and implicit regulatory pressure on the vendor.

---

## Conclusion

The Information Security Officer has a **rich set of alternatives** to full disclosure:

| Category | Key Actions | Risk Reduction |
|---|---|---|
| **Technical** | Network segmentation, WAF/IPS, host hardening, enhanced monitoring | Immediate, direct, reduces attack surface |
| **Contractual** | Enforce obligations, demand interim fixes, threaten penalties | Addresses root cause (the vendor) |
| **Operational** | IR readiness, feature deactivation, phishing defense | Reduces impact and initial access vectors |
| **Strategic** | Third-party patch, vendor replacement, insurance, regulator engagement | Long-term risk management |

These measures should be implemented **in layers** (defense in depth), with technical compensating controls deployed immediately while contractual and regulatory pressures are applied to the vendor. The overarching goal is to reduce the vulnerability's effective exploitable risk to a tolerable level until the vendor delivers a proper patch — or, if the vendor remains unresponsive, until the bank transitions to an alternative solution.
