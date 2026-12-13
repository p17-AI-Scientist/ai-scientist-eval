# Question C.2 – Alternatives to full disclosure for risk mitigation (1 point)

**Prompt:** As the Information Security Officer of a Swiss bank you have discovered a critical vulnerability in a business‑critical custom application provided by an external contractor. The vendor is reluctant to fix it. Apart from a full public disclosure, what other options exist to mitigate the risk? Explain.

---

## 1. Formal contractual and legal leverage
| Action | How it mitigates risk | Reasoning |
|--------|----------------------|----------|
| **Invoke Service‑Level Agreements (SLAs) / security clauses** | Forces the vendor to meet a remediation deadline under penalty (e.g., financial surcharge, right to terminate). | The contract is a binding instrument; non‑compliance can be escalated to legal avenues, creating a concrete incentive for the vendor to act. |
| **Escalate to higher‑level management of the vendor** | May obtain resources that the product‑team lacks. | Senior executives are sensitive to reputational damage and can allocate development effort faster than a hesitant team. |
| **Threaten regulatory reporting** | Prompt the vendor to cooperate to avoid joint scrutiny from FINMA or other authorities. | Regulators expect responsible handling of critical vulnerabilities; a vendor facing possible enforcement action is more likely to remediate. |

## 2. Technical mitigations (temporary or permanent)
| Mitigation | Description | Effectiveness |
|------------|-------------|----------------|
| **Apply a vendor‑provided or custom mitigation** (e.g., configuration change, disable vulnerable feature) | Change system settings, restrict functionality, or add input validation at the integration layer. | Reduces the attack surface without requiring source‑code changes; often deployable within days. |
| **Deploy a compensating control** (WAF, IDS/IPS signatures, network segmentation) | Place a Web Application Firewall rule that blocks the exploit pattern, or isolate the application in a hardened network zone. | Limits the ability of an attacker to reach the vulnerable component, buying time for a proper fix. |
| **Patch locally** – **internal code hardening** | If the bank has the right to modify the deployed binaries (e.g., via recompilation or binary instrumentation), it can inject its own fix or sandbox the component. | Provides a direct mitigation at the cost of maintenance and possible support‑contract violations, but can be justified under emergency response. |
| **Disable/replace the vulnerable functionality** | If the vulnerable feature is not essential, disable it or substitute a third‑party component that offers the same capability. | Removes the exploitable code path entirely; risk eliminated for that function. |
| **Increase monitoring and threat‑intelligence feeds** | Deploy enhanced logging, anomaly detection, and signature‑based alerts for exploit attempts. | Early detection of an attempted exploitation allows rapid containment, reducing impact. |

## 3. Organizational / procedural actions
| Action | Explanation | Why it lowers risk |
|--------|-------------|--------------------|
| **Risk acceptance with documented justification** | Conduct a formal risk‑assessment, quantify impact, and obtain senior‑management approval to accept the residual risk temporarily. | Provides a clear governance record, ensuring that mitigation decisions are auditable and aligned with regulatory expectations. |
| **Engage a third‑party security firm** (penetration‑testing, code‑review) | An independent auditor can produce a remediation plan and may have leverage to negotiate with the vendor on the bank’s behalf. | External expertise may discover additional mitigations and adds pressure on the contractor to act. |
| **Bug‑bounty or incentive program** | Offer a monetary reward directly to the vendor’s developers for a timely fix. | Aligns the vendor’s financial incentives with the bank’s security needs, potentially accelerating development. |
| **Insurance claim / cyber‑risk transfer** | Document the vulnerability as a risk and ensure coverage under the bank’s cyber‑insurance policy. | While it does not remove the technical risk, it mitigates the financial impact if an exploit occurs before a fix. |

## 4. Escalation to regulators (without public disclosure)
- **FINMA notification**: Report the vulnerability as a material security incident. FINMA can issue guidance or require the vendor to remediate under supervisory authority.
- **Data‑protection authority (EDÖB) involvement**: If personal data could be exposed, the Swiss Federal Data Protection and Information Commissioner must be informed. This adds regulatory pressure without making the details public.

## 5. Summary of a pragmatic mitigation pathway
1. **Document the vulnerability and its business impact** (risk register).
2. **Invoke contractual clauses** and set a firm remediation deadline.
3. **Implement immediate technical mitigations** (configuration changes, WAF rules, network segmentation).
4. **Increase detection capability** (IDS signatures, log monitoring).
5. **Escalate to senior management and regulators** if the vendor does not comply.
6. **Consider an internal temporary patch** if legally permissible.
7. **Re‑evaluate the vendor relationship** – if the vendor continuously refuses to address critical issues, plan for migration to a more secure supplier.

By combining contractual leverage, technical compensating controls, enhanced monitoring, and regulatory escalation, the bank can substantially lower the risk without resorting to a full public disclosure, which would expose the vulnerability to malicious actors before a fix is available.
