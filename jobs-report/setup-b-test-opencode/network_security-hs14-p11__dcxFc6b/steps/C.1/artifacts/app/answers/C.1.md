# Question C.1 (1 point)

## Will a full disclosure help if the vendor is hesitant to fix the critical vulnerability?

### 1. Definition of full disclosure
Full disclosure means publishing **all technical details** of the vulnerability (proof‑of‑concept exploit, affected versions, remediation guidance) **without prior remediation** by the vendor. The information becomes public knowledge and is accessible to anyone – defenders, attackers, and the vendor alike.

### 2. Potential benefits for the bank (information‑security officer)
| Benefit | Reasoning |
|---------|-----------|
| **Increased pressure on the vendor** | Public scrutiny (media, regulator, customers) creates a reputational and possibly legal incentive for the external contractor to prioritise a fix. |
| **Awareness for downstream users** | Other organisations using the same customized component become aware of the risk and may implement temporary mitigations (e.g., network segmentation, IDS signatures) that also protect the bank. |
| **Regulatory compliance evidence** | Demonstrates to the FINMA (Swiss Financial Market Authority) that the bank took *reasonable* steps to mitigate the risk after the vendor refused to act, which can be relevant for audit trails. |
| **Facilitates independent remediation** | Third‑party security firms or the bank’s own development team can develop a patch or workaround once the details are public, reducing dependence on the reluctant vendor. |

### 3. Counter‑arguments – why full disclosure may be harmful
| Risk | Explanation |
|------|------------|
| **Accelerated weaponisation** | Attackers obtain a ready‑made exploit instantly; given the vulnerability is critical, the window of exposure for the bank widens dramatically. |
| **Legal and contractual fallout** | The contract with the vendor may contain confidentiality clauses; breaching them could expose the bank to breach‑of‑contract claims or penalties. |
| **Regulatory penalty** | FINMA expects confidentiality of undisclosed vulnerabilities that could affect systemic stability; premature public release may be viewed as negligent. |
| **Damaged business relationship** | Full disclosure can sever ties with the contractor, making future procurement and support more difficult, potentially increasing long‑term risk. |

### 4. Cost‑benefit analysis in the bank’s context
1. **Likelihood of exploitation** – Critical vulnerabilities in business‑critical applications are *high‑value* targets. If the vulnerability is already known to the attacker community (even partially), the marginal increase in exploitation risk from full disclosure is relatively small.
2. **Mitigation timeline** – The bank can implement *temporary controls* (e.g., firewall rules, application‑level input sanitisation, runtime monitoring) within days, limiting immediate damage while the disclosure process unfolds.
3. **Regulatory obligations** – Swiss banks must report material security incidents and demonstrate risk management. A documented full‑disclosure process, combined with evidence of attempted vendor engagement, satisfies the principle of *reasonable diligence*.

### 5. Conclusion
A **full disclosure can be helpful** **only if** the following conditions are met:
- The bank can **immediately deploy mitigating controls** to reduce the attack surface.
- The legal review confirms that no contractual confidentiality is being violated, or that the disclosure is justified under a *duty to protect* public interest.
- The expected **pressure on the vendor** outweighs the **risk of rapid exploitation**.

When these conditions hold, full disclosure creates external pressure that is often the most effective lever to obtain a fix from an otherwise reluctant vendor.  Conversely, if mitigation is not feasible, or legal constraints prohibit disclosure, the strategy becomes counter‑productive and may expose the bank to greater risk.

---
*Answer prepared for the university exam on Security Ecosystem, Evasion Modeling, Detection Failures and Endpoint Security.*