# Question C.1 – Full disclosure when the vendor is hesitant (1 point)

**Prompt:** As the Information Security Officer of a Swiss bank you have identified a critical vulnerability in a business‑critical, custom application supplied by an external contractor. The vendor is reluctant to fix the issue. Will a full disclosure help you? Explain.

---

## 1. Definition of full disclosure
Full disclosure means publishing *all* technical details of the vulnerability (description, proof‑of‑concept, affected versions, mitigation steps) to the public domain, typically after a reasonable private‑notification period.

---

## 2. What the IS‑Officer needs to achieve
1. **Protect the bank** – eliminate or mitigate the risk to confidentiality, integrity, and availability.
2. **Meet regulatory obligations** – Swiss FINMA and GDPR‑related rules require timely remediation and, where appropriate, reporting of security incidents.
3. **Preserve contractual leverage** – enforce SLAs or contractual clauses that obligate the vendor to provide a fix.

---

## 3. Effects of full disclosure on the above objectives
| Impact | Positive effect | Negative effect |
|--------|----------------|-----------------|
| **Vendor pressure** | Public attention can force the contractor to allocate resources and release a patch quickly to protect its reputation. | If the vendor feels coerced, it may terminate the contract or refuse further collaboration, leaving the bank without a maintenance path. |
| **Risk to the bank** | In theory the disclosure could encourage a rapid patch, reducing the vulnerability’s lifetime. | As soon as the details are public, adversaries gain a ready‑to‑use weapon. The bank’s environment may be exposed before a fix is deployed, increasing the immediate threat. |
| **Regulatory standing** | Demonstrating that the bank acted responsibly (private notification, reasonable remediation window) aligns with “responsible disclosure” expectations. | An indiscriminate public dump could be interpreted as negligence because the bank knowingly increased the attack surface, potentially breaching FINMA’s duty of care. |

---

## 4. Reasoned conclusion
A full public disclosure *does not* directly help the IS‑Officer in the short term. The primary goal—protecting the bank—requires the vulnerability to be closed *before* attackers can exploit it. Publishing the exploit before a patch is available raises the probability of a successful attack on the bank’s own systems and may breach regulatory expectations of prudent risk handling.

The only indirect benefit is the pressure it can place on the vendor to act faster. However, that benefit is outweighed by the immediate increase in exploitable exposure and the potential loss of contractual goodwill.

**Therefore, full disclosure is not an advisable strategy for the IS‑Officer.** The preferable approach is:
1. Continue private negotiations, invoking any contractual or legal obligations (e.g., breach‑of‑contract clauses, FINMA‑mandated remediation timelines).
2. If the vendor remains uncooperative, consider exercising contractual remedies such as demanding an independent security audit, switching vendors, or seeking legal recourse.
3. Escalate internally to senior management and, if required, to regulators, documenting all steps taken.

These actions protect the bank while preserving the responsible‑disclosure principle.
