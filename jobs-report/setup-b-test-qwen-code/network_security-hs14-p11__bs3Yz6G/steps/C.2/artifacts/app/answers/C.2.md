# Question C.2: Alternatives to Full Disclosure for Mitigating Risk (1 point)

Yes — there are multiple options short of full public disclosure to mitigate the risk posed by a critical vulnerability in customized business-critical software when the vendor is hesitant to fix it. These alternatives can be categorized into **compensating technical controls**, **contractual and commercial leverage**, **alternative sourcing**, and **structured/coordinated disclosure channels**.

---

## 1. Compensating Technical Controls (Defense-in-Depth)

Even without a patch, the bank can significantly reduce exploitable risk through **compensating controls** that block or hinder exploitation without requiring the vendor to act.

### a. Network Segmentation and Micro-Segmentation

Isolate the affected application within a **highly restricted network zone** (DMZ) with strict egress and ingress controls. Restrict access to the application by:
- Allowing connections only from whitelisted IP addresses (e.g., specific internal workstations or API consumers).
- Blocking all unnecessary lateral movement paths to core banking systems.
- Using zero-trust network access (ZTNA) policies that require continuous authentication.

This limits the attack surface to only known, authorized endpoints, making remote exploitation significantly harder.

### b. Web Application Firewall (WAF) and Intrusion Prevention Systems (IPS)

Deploy **signature-based or behavior-based WAF rules** to detect and block exploit patterns associated with the vulnerability. Even without a vendor patch, the bank's own security team or a third-party security provider may be able to write custom detection rules based on the technical characteristics of the vulnerability (e.g., anomalous request patterns, malformed inputs, specific API call sequences).

Similarly, IPS appliances can be configured to drop packets matching exploit signatures. Cloud-based WAF services (e.g., Cloudflare, Akira, AWS WAF) allow rapid rule deployment with minimal latency.

### c. Application-Level Mitigations

If the bank has **source code access or architectural influence** over the customized software (common in custom-built applications), it may be able to:
- **Patch the vulnerability internally** and build a custom fix, deploying it without waiting for the vendor.
- **Implement input validation and sanitization** at the application layer to prevent exploit payloads from being processed.
- **Disable the vulnerable functionality** or module if it is non-essential to core operations (feature flagging).
- **Introduce API gateway throttling and rate limiting** to slow down exploitation attempts.

### d. Host-Based Protections

- **Application whitelisting:** Prevent unauthorized executables from running on hosts serving the application.
- **Endpoint Detection and Response (EDR):** Deploy EDR agents to detect post-exploitation behavior (e.g., privilege escalation, lateral movement, unusual process spawning).
- **Hardened configurations:** Disable unnecessary services, reduce attack surface via CIS benchmarks, and enforce least privilege.

### e. Monitoring and Alerting Enhancements

Increase surveillance on systems running the vulnerable application:
- Enable verbose application and system logging.
- Deploy honeypots or deception technology to detect and alert on attempted exploitation.
- Integrate security events with the SIEM for real-time correlation and alerting.
- Conduct targeted threat hunting for indicators of compromise (IOCs) related to the vulnerability.

---

## 2. Contractual and Commercial Leverage

As a paying customer of the customized software, the bank has **commercial leverage** over the vendor that it can use to compel action without public disclosure.

### a. Invoke Contractual Obligations and SLAs

Most vendor contracts for business-critical software include **Service Level Agreements (SLAs)** that specify:
- Maximum response times for critical/high-severity vulnerability fixes.
- Remediation timelines.
- Penalties or service credit provisions for non-compliance.

The bank can formally invoke these provisions, issuing a contractual notice of breach and demanding a remediation timeline.

### b. Withhold Payment or Threaten Termination

The bank can **suspend or withhold contract payments** (if payment milestones are tied to deliverables or maintenance obligations) and issue a formal notice of intent to terminate the contract for cause. For many vendors, losing a banking client — especially a Swiss bank, which is a prestigious and financially significant customer — represents a substantial commercial risk that outweighs the cost of a fix.

### c. Escalate Within the Vendor Organization

Move beyond the initial support contact and **escalate to senior management, the CTO, or the board** of the vendor organization. Vulnerability response that is slow at the support level may receive urgent attention when escalated to decision-makers who understand the reputational and legal risks of inaction.

### d. Engage Legal Counsel

Issue a **formal legal demand** asserting that the vendor's failure to fix a known critical vulnerability in a business-critical system constitutes a breach of the implied duty of fitness for purpose or professional standards. This raises the vendor's exposure to liability and may motivate a response.

---

## 3. Alternative Sourcing and Workarounds

### a. Seek a Third-Party Patch or Fix

Since the software is customized, the bank may have the right (under the development contract) to **commission an alternative vendor or the bank's own development team** to create a patch. This sidesteps the hesitant original vendor entirely. Many outsourcing contracts include clauses that allow the client to engage third-party developers under certain conditions.

### b. Replace or Migrate Away from the Vendor's Software

If the vendor is unresponsive and the risk is unmanageable, the bank should evaluate whether the application can be **replaced, rebuilt, or migrated** to an alternative solution. While this is a longer-term strategy and may involve significant cost and operational disruption, it eliminates the dependency on an unresponsive vendor. A phased migration (running the vulnerable system in parallel with a replacement during transition) can mitigate operational risk.

### c. Manual Workarounds

If the vulnerable functionality can be performed manually or through alternative tools, temporarily **disable the automated component** and implement manual processes as a stopgap. This is disruptive but eliminates the exploitation vector entirely.

---

## 4. Structured and Coordinated Disclosure Channels

If direct vendor engagement and commercial leverage have failed, there are **targeted disclosure channels that exert pressure without full public exposure**.

### a. Coordinated Vulnerability Disclosure (CVD)

Engage a **trusted third party** such as a CERT (e.g., CERT-ETH in Switzerland, or a regional CERT) to mediate between the bank and the vendor. CERTs can apply diplomatic and technical pressure on the vendor while maintaining confidentiality during the remediation period. This is less destructive than full public disclosure but still creates accountability.

### b. Information Sharing and Analysis Centers (ISACs)

Share the vulnerability information within the **Financial Services Information Sharing and Analysis Center (FS-ISAC)** or a similar sectoral ISAC. This allows other affected organizations to coordinate response efforts and collectively pressure the vendor, while keeping details confidential within the membership. Collective action by multiple banks is significantly more powerful than a single bank's efforts.

### c. Private Responsible Disclosure to Security Researchers

Engage a **paid security research firm** (e.g., Mandiant, Kaspersky, CrowdStrike) to independently verify the vulnerability and work with the vendor under a private responsible disclosure agreement. Security firms often have established channels and credibility with vendors that a single customer may lack, and their involvement can signal that the issue will become public if the vendor does not act.

---

## Summary Table of Alternatives

| Category | Option | Timeframe | Risk Reduction | Vendor Relationship Impact |
|---|---|---|---|---|
| **Technical** | Network segmentation | Hours–Days | High (limits exposure) | None |
| **Technical** | WAF/IPS rules | Hours–Days | High (blocks exploits) | None |
| **Technical** | Internal/custom patch | Days–Weeks | Very High (removes vulnerability) | None |
| **Technical** | EDR and enhanced monitoring | Hours–Days | Medium–High (detects exploitation) | None |
| **Commercial** | Contract/SLA enforcement | Days | Medium–High (compels action) | Strained |
| **Commercial** | Payment withholding / termination threat | Days | High (strong incentive) | Damaged |
| **Alternative** | Third-party fix | Days–Weeks | High | None (bypasses vendor) |
| **Alternative** | Migrate to alternative software | Weeks–Months | Very High (long-term) | Terminated |
| **Structured** | CERT mediation | Days–Weeks | Medium | Strained but constructive |
| **Structured** | ISAC collective pressure | Days–Weeks | Medium–High | Strained |

---

## Conclusion

Full public disclosure is only one tool in the risk-mitigation arsenal. For a Swiss bank facing an unresponsive vendor, **compensating technical controls** (network segmentation, WAF rules, internal patching, enhanced monitoring) provide the fastest and most direct risk reduction without the severe downsides of public disclosure. These should be implemented **immediately** upon vulnerability discovery. **Commercial leverage** (contract enforcement, payment withholding, escalation) and **alternative sourcing** (third-party fixes, migration planning) address the root cause — the vendor's inaction — without exposing the bank to exploitation risk. **Structured disclosure channels** (CERT mediation, ISAC sharing) offer a middle ground when commercial pressure alone is insufficient. The optimal strategy combines **technical risk reduction now** with **commercial and structural solutions for sustained remediation**.
