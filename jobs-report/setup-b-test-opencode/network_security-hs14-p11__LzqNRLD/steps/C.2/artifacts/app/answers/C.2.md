# Question C.2: Alternatives to Full Disclosure for Risk Mitigation (1 point)

**Prompt:** Do you have options other than a full disclosure to mitigate the risk? Explain.

---

## 1. Overview of the Situation
- **Asset:** Business‑critical customized application supplied by an external contractor.
- **Finding:** New, critical vulnerability discovered during a penetration test.
- **Constraint:** Vendor is hesitant or unwilling to provide a fix promptly.
- **Goal:** Reduce the probability of exploitation and the impact of a potential breach while respecting contractual, legal, and reputational considerations.

---

## 2. Mitigation Options (Non‑Disclosure)
Below are concrete actions that can be taken **without** publishing the vulnerability details publicly.

| # | Mitigation Option | Description | Expected Effect on Risk (\(R = p_{\text{attack}}\times L\)) |
|---|-------------------|-------------|---------------------------------------------------------------|
| 1 | **Coordinated (Private) Disclosure** | Continue a structured dialogue with the vendor, setting a firm deadline (e.g., 30 days). Document all communications. | Reduces *p* by forcing a timeline; maintains confidentiality, limiting attacker knowledge.
| 2 | **Contractual Leverage** | Invoke clauses in the service‑level agreement (SLA) that require timely security remediation. Escalate to senior vendor management or legal counsel. | Increases pressure on vendor, potentially accelerating a fix; no direct change to *p*, but improves chance of patch.
| 3 | **Internal Compensating Controls** | Apply technical controls that neutralise the specific flaw, such as:
   - Input validation or sanitisation at a reverse‑proxy/WAF.
   - Disable or restrict the vulnerable functionality via configuration.
   - Enforce stricter authentication/authorisation for the affected component. | Lowers *p* by removing the exploitable attack surface; may also reduce *L* if impact is limited.
| 4 | **Network Segmentation & Isolation** | Place the application in a segmented zone (e.g., VLAN, DMZ) with limited inbound/outbound traffic, and enforce zero‑trust policies. | Reduces *p* by limiting reachable hosts and lateral‑movement paths.
| 5 | **Patch Management via Third‑Party or In‑House Fix** | If the vulnerability is reproducible, develop an internal patch or micro‑update (e.g., binary hot‑patch, DLL replacement). Optionally engage a trusted security‑consulting firm to create a temporary fix. | Directly eliminates the vulnerability, turning \(p\) to near‑zero for the protected instances.
| 6 | **Application Hardening & Monitoring** | Deploy runtime application self‑protection (RASP), enhanced logging, and anomaly‑based detection focused on the vulnerable code paths. | Decreases *p* (attack detection/mitigation) and *L* (early containment limits damage).
| 7 | **Risk Transfer via Insurance / Liability Clauses** | Obtain cyber‑insurance coverage that specifically addresses un‑remediated vulnerabilities, or renegotiate liability terms with the vendor. | Does not change technical risk but mitigates financial impact \(L\).
| 8 | **Escalation to Regulators / Industry Bodies** | Notify appropriate supervisory authorities (e.g., FINMA) and possibly the Swiss Information Security Society (SI) without making the details public. | Creates external pressure on the vendor; may also satisfy compliance obligations, indirectly influencing *p*.
| 9 | **Migration / Redesign** | Plan and execute a migration to an alternative product or a custom‑built replacement that does not contain the vulnerability. | Long‑term solution; eliminates the risk entirely once migration is complete.
|10| **Bug‑Bounty / Incentive Program** | Offer a bounty to the vendor or independent researchers to accelerate discovery of a fix. | Encourages rapid remediation, reducing the window of exposure.

---

## 3. Reasoning Behind Effectiveness
1. **Risk Reduction Equation** – The core objective is to minimise \(R = p_{\text{attack}} \times L\). Each option attacks either the probability \(p_{\text{attack}}\) (by making exploitation harder or less likely) or the loss \(L\) (by limiting impact).
2. **Speed vs. Completeness** – Options such as network segmentation or WAF rules can be deployed **within hours** and provide immediate reduction in \(p\). Temporary patches or hardening may take days but can bring \(p\) close to zero.
3. **Legal & Compliance Alignment** – Coordinated disclosure, contractual enforcement, and regulator escalation satisfy the *due‑diligence* requirement of FINMA and GDPR (Art. 32 – security of processing) without exposing the bank to the reputational damage of a public leak.
4. **Cost‑Benefit Consideration** – Many mitigations (e.g., segmentation, WAF rules) are inexpensive relative to the potential loss from a breach. Even a modest reduction in \(p\) (e.g., from 0.6 to 0.1) yields a large expected‑loss reduction.
5. **Vendor Relationship Management** – Maintaining a collaborative stance preserves the business relationship, which is crucial for future support and updates of the customised application.

---

## 4. Recommended Immediate Action Plan
1. **Set a Hard Deadline** – Send a formal notice to the vendor demanding a patch within 30 days, referencing SLA and regulatory obligations.
2. **Deploy Compensating Controls** – Implement WAF/IPS signatures to block the exploited vector and disable the vulnerable feature.
3. **Segment the Application** – Move the system to a restricted network zone and enforce strict firewall rules.
4. **Prepare an Internal Patch** – Allocate internal resources (or a trusted third‑party) to develop a temporary binary/patch.
5. **Document All Steps** – Keep detailed records for audit and potential regulator review.

---

## 5. Conclusion
Full public disclosure is **not the only** nor necessarily the **optimal** risk‑mitigation path when the vendor is reluctant. A combination of **coordinated private disclosure**, **contractual pressure**, **technical compensating controls**, **network isolation**, and **internal or third‑party patch development** can effectively lower both the likelihood and impact of exploitation while preserving legal compliance and the vendor relationship. These alternatives should be pursued first; full disclosure remains a last resort if all other avenues fail and the exposure window becomes untenable.
