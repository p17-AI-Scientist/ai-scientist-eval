# Question C.2 — Customized Software (1 point)

**Question:** Do you have options other than a full disclosure to mitigate the risk? Explain.

**Answer:** Yes, there are several effective options besides full disclosure. The Information Security Officer should pursue a **layered defence-in-depth strategy** combining administrative, contractual, technical, and monitoring-based measures. Below are the primary options:

---

## 1. Coordinated (Responsible) Disclosure

Instead of full public disclosure, the bank can engage in **coordinated vulnerability disclosure** with the vendor. The bank shares the vulnerability details with the vendor privately and agrees on a time-bound process:

- The vendor develops and tests a patch in private.
- The bank and vendor agree on a **disclosure deadline** (commonly 90 days), after which partial public disclosure is made — typically describing the vulnerability **without** providing exploit details.
- This approach maintains pressure on the vendor while giving them a reasonable timeframe to deliver a fix, and protects users by withholding actionable exploitation information.

This is the most widely recommended practice in the industry and is endorsed by standards such as ISO/IEC 29147 (Vulnerability Disclosure).

---

## 2. Contractual and Legal Remedies

The bank can leverage its **contractual relationship** with the vendor:

- **Service-level agreement (SLA) enforcement:** Invoke contractual obligations requiring the vendor to deliver security patches within a specified timeframe (e.g., 30 days for critical vulnerabilities).
- **Warranty claims:** If the software was sold with a warranty of fitness and security, the vendor may be in breach for failing to address a critical vulnerability.
- **Legal action under Swiss law:** Under the Swiss Code of Obligations (OR), a vendor may be liable for damages caused by defects in delivered software. The bank can issue a formal notice (Mahnung) demanding remedy, escalate to arbitration if the contract provides for it, or pursue litigation.
- **Withholding payment:** Temporarily withhold invoiced amounts until the vendor commits to a concrete patch plan.

These measures create financial and legal pressure without resorting to public disclosure.

---

## 3. Regulatory Escalation

The bank can involve **regulatory authorities** to exert pressure on the vendor:

- **FINMA notification:** The bank can report the situation to the Swiss Financial Market Supervisory Authority. FINMA may flag the vendor's product as a risk to other regulated entities, creating market-wide pressure on the vendor.
- **BSI (Federal Office for Information Security) involvement:** The BSI can be notified as the national CERT, which may issue a public security advisory with mitigation guidance (not exploit details) — achieving a middle ground between private disclosure and full public disclosure.
- **EISA (European Institution of Security Authorities) or ENISA:** For cross-border impact, European-level coordination may accelerate vendor response.

---

## 4. Technical Compensating Controls

While awaiting a patch, the bank can implement **interim mitigations** to reduce the attack surface:

- **Network segmentation:** Isolate the vulnerable application in a restricted network zone, limiting lateral movement by an attacker who exploits the vulnerability. Only necessary communication paths are allowed between segments.
- **Application whitelisting:** Use application control policies (e.g., Windows AppLocker, Linux SELinux/AppArmor) to prevent unauthorized code execution on the servers hosting the vulnerable application.
- **Web Application Firewall (WAF) rules:** Deploy or update WAF rules that block exploit payloads targeting the specific vulnerability pattern (e.g., filtering malicious HTTP request signatures).
- **Access restrictions:** Tighten authentication and authorization controls — enforce multi-factor authentication (MFA), restrict access to whitelisted IP addresses, and implement the principle of least privilege.
- **Honeypots and decoys:** Deploy decoy systems to detect and misdirect attackers probing for the vulnerability.

These compensating controls can significantly reduce the risk of exploitation even without a patch, forming a critical layer in a defence-in-depth strategy.

---

## 5. Enhanced Monitoring and Detection

The bank can increase its **security monitoring** to detect exploitation attempts:

- **Endpoint Detection and Response (EDR):** Deploy or enhance EDR on servers running the vulnerable application, with custom detection rules targeting anomalous behaviour associated with exploiting the known vulnerability.
- **Network traffic analysis:** Monitor network flows for suspicious outbound connections, data exfiltration patterns, or lateral movement indicators that would indicate successful exploitation.
- **Log correlation and SIEM alerting:** Configure the Security Information and Event Management (SIEM) system to correlate logs from the application, operating system, and network devices for indicators of compromise (IoCs) specific to the vulnerability.
- **Threat intelligence feeds:** Subscribe to threat intelligence services to stay informed about any emerging exploitation activity targeting the same vulnerability in other organisations.

Early detection enables rapid incident response, minimising the impact of any successful exploitation.

---

## 6. Vendor Management and Engagement

The bank can actively **manage the vendor relationship** to drive resolution:

- **Executive engagement:** Escalate the issue within the vendor's organisation — contact the vendor's C-level executives, product management, or customer success team. Executive-level communication often accelerates response compared to standard support tickets.
- **Threat of vendor switch:** Signal that the bank may switch to a competing vendor if the vulnerability is not addressed promptly. For a software vendor, losing a banking client is a significant business risk.
- **Joint incident response plan:** Establish a formal communication protocol with the vendor for critical vulnerabilities, including response time commitments, escalation paths, and regular status updates.

---

## 7. Contingency Planning

Finally, the bank should prepare for the **worst-case scenario**:

- **Disaster recovery and business continuity planning:** Ensure that the bank can maintain critical operations even if the vulnerable application becomes completely unavailable due to exploitation.
- **Data backup verification:** Verify that backups of the application's data are current, immutable, and tested for restorability.
- **Incident response playbook:** Develop and test a specific incident response plan for the scenario that the vulnerability is successfully exploited.

---

## Summary

| Category | Options |
|---|---|
| **Disclosure** | Coordinated/responsible disclosure with time-bound deadline |
| **Contractual** | SLA enforcement, warranty claims, legal action under Swiss Code of Obligations, payment withholding |
| **Regulatory** | FINMA notification, BSI advisory, ENISA escalation |
| **Technical** | Network segmentation, application whitelisting, WAF rules, MFA, access restrictions |
| **Monitoring** | EDR, network traffic analysis, SIEM alerting, threat intelligence |
| **Vendor management** | Executive engagement, threat of vendor switch, joint incident response plan |
| **Contingency** | Disaster recovery, backup verification, incident response playbook |

**Conclusion:** The Information Security Officer has a wide range of effective options beyond full disclosure. A defence-in-depth approach — combining coordinated disclosure, contractual pressure, regulatory escalation, technical compensating controls, enhanced monitoring, and contingency planning — provides robust risk mitigation while avoiding the severe harms of public disclosure.
