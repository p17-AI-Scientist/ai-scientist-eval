# Question C.1: Full Disclosure When Vendor Is Reluctant (1 point)

**Will a full disclosure help the Information Security Officer when the vendor is hesitant to fix the critical vulnerability?**

---

### 1. Definition of full disclosure in this context
Full disclosure = publishing the technical details of the vulnerability (including proof‑of‑concept exploit) together with an assessment of its impact, after giving the vendor a reasonable remediation window. The information becomes publicly available to all stakeholders (customers, regulators, security community, potential attackers).

---

### 2. Potential benefits of full disclosure
| Benefit | Explanation |
|---------|------------|
| **Increases pressure on the vendor** | Public visibility (media, regulators, customers) creates reputational and contractual incentives for the vendor to prioritize a fix. |
| **Raises awareness among downstream users** | The bank’s clients, auditors, and other organisations using the same application become aware of the risk and can apply temporary mitigations (e.g., configuration changes, network segmentation). |
| **Enables coordinated remediation** | Other parties (security researchers, CERTs) may contribute patches or work‑arounds, accelerating the overall mitigation timeline. |
| **Fulfills regulatory transparency obligations** | Certain Swiss and EU regulations (e.g., FINMA, GDPR) require disclosure of material security incidents to affected parties; full disclosure can demonstrate compliance. |

---

### 3. Significant drawbacks and risks
| Drawback | Reasoning |
|----------|----------|
| **Accelerates attacker exploitation** | Once public, adversaries can weaponise the vulnerability against organisations that have not yet applied mitigations, potentially causing damage before a patch is released. |
| **Legal and contractual exposure** | Publishing details may breach confidentiality clauses in the contract with the external contractor, exposing the bank to civil liability. |
| **Potential loss of leverage** | The bank may lose the ability to negotiate a private, coordinated fix, as the vendor may adopt a defensive posture (e.g., refuse to cooperate). |
| **Reputational impact on the bank** | Disclosure may be interpreted by the public as the bank’s failure to secure its systems, even though the root cause lies with the vendor. |

---

### 4. Cost‑Benefit analysis for the specific scenario
1. **Criticality and business impact** – The vulnerability is *critical* in a *business‑critical* application.   Failure to mitigate quickly could lead to financial loss, regulatory fines, or loss of client trust.
2. **Vendor’s willingness** – The vendor is *hesitant*; no concrete remediation timeline is offered.  Internal mitigation (e.g., network isolation, compensating controls) can reduce but not eliminate risk.
3. **Regulatory environment** – Swiss financial institutions are subject to FINMA guidance that obliges timely risk mitigation and, where appropriate, disclosure to affected parties.  Failure to act could trigger supervisory action.
4. **Availability of mitigations** – If short‑term technical controls (e.g., disabling the vulnerable feature, applying input validation) are feasible, the window of exposure can be narrowed.

Given these points, the **net benefit of full disclosure** is realized **only if** the increase in pressure on the vendor *outweighs* the added risk of active exploitation.

---

### 5. Recommended course of action
1. **Escalate internally** – Document the finding, impact, and vendor’s reluctance; present to senior management and the board to obtain approval for a disclosure strategy.
2. **Engage regulator early** – Inform FINMA (or the relevant supervisory authority) of the unresolved critical vulnerability; regulators often can compel the vendor to act.
3. **Apply compensating controls** – Immediately isolate the application, restrict network access, enforce strict authentication, and monitor logs for suspicious activity.
4. **Set a short public‑disclosure deadline** – Communicate the issue to the vendor with a firm, reasonable deadline (e.g., 30 days).  If no fix is provided, proceed with full disclosure, ensuring that:
   - The advisory includes recommended mitigations for all affected parties.
   - Legal counsel reviews the disclosure to minimise liability.
5. **Coordinate with the security community** – Share the advisory with national CERTs and industry Information Sharing and Analysis Centers (ISACs) to broaden defensive preparations.

---

### 6. Conclusion
A full disclosure **can help** by compelling the vendor to act and by informing all affected stakeholders, but it also **introduces significant risks** of exploitation and possible legal repercussions.  The decision should be taken only after:
- Exhausting all private remediation negotiations;
- Implementing strong interim mitigations;
- Securing senior‑management and regulatory backing;
- Obtaining legal clearance.

When these pre‑conditions are met, full disclosure becomes a viable tool to protect the bank’s interests and the broader ecosystem.
