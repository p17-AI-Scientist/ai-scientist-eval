# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 3

# Question C: Customized Software

## Problem context

Assume you are the Information Security Officer of a Swiss bank. During routine penetration testing you discover a new critical vulnerability in a business-critical customized application provided by an external contractor. Now, you have to decide how to solve the problem.

## Question C.1 (1 point)

If the vendor of this software is hesitant in fixing the vulnerability, will a full disclosure help you? Explain.

## How to submit

Write your complete answer to `/app/answers/C.1.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 3

# Question C.1 – Full Disclosure when Vendor is Hesitant

**Answer:**  A full disclosure is *unlikely* to be a helpful or appropriate response in this situation.  The reasons are detailed below.

---

## 1. Legal and contractual obligations
1. **Confidentiality & Non‑Disclosure Agreements** – As the Information Security Officer of a Swiss bank, you are bound by internal policies, client confidentiality, and often by contractual terms with the external contractor.  Publicly revealing a critical vulnerability without the vendor’s consent may breach these agreements and could expose the bank to legal liability.
2. **Data‑Protection Law (Swiss GDPR equivalent – DSGVO)** – Disclosing exploitable details may increase the risk of an actual breach, contravening the duty to protect personal data under the *Bundesgesetz über den Datenschutz* (DSG) and the *Datenschutz‑Verordnung* (DSV).
3. **Regulatory expectations** – FINMA’s guidelines on *Information Security and Resilience* require that banks manage vulnerabilities in a controlled manner, prioritising remediation over public exposure.

---

## 2. Practical security considerations
1. **Attack surface exposure** – Full disclosure makes the vulnerability known to the entire threat‑actor community.  If the vendor does not remediate promptly, the window of exposure widens, increasing the probability of exploitation.
2. **Risk mitigation** – The bank can apply temporary mitigations (e.g., network segmentation, access controls, monitoring) while negotiating a fix.  Public disclosure would undermine these controls by potentially prompting attackers to attempt exploitation before mitigations are fully deployed.
3. **Vendor leverage** – A private, coordinated disclosure (sometimes called *responsible disclosure*) preserves leverage.  The vendor is more likely to allocate resources to a fix when the issue is communicated directly and confidentially, because the reputational impact is contained.

---

## 3. Ethical and industry‑standard practice
1. **Responsible disclosure frameworks** – The *ISO/IEC 29147* (Vulnerability Disclosure) and *CERT* guidelines advocate a staged approach: (a) private reporting, (b) vendor remediation, (c) limited public advisory after a reasonable fix window (typically 90 days).  Full disclosure skips the remediation phase, violating these standards.
2. **Precedent** – Numerous case studies (e.g., the *Heartbleed* or *EternalBlue* disclosures) show that coordinated disclosure leads to patches being released whereas immediate full disclosure resulted in widespread exploitation before mitigations were available.

---

## 4. Strategic considerations for the bank
1. **Business continuity** – The priority is to keep the business‑critical system operational.  Public disclosure could erode customer confidence and trigger regulatory scrutiny.
2. **Negotiation power** – By keeping the vulnerability confidential, the bank can negotiate service‑level‑agreement (SLA) penalties, demand a rapid fix, or consider alternative solutions without alerting competitors or attackers.

---

## 5. Recommended course of action
1. **Document the vulnerability internally** and notify senior management, legal, and compliance.
2. **Issue a formal, private vulnerability report to the vendor** – include proof of concept, impact analysis, and a remediation deadline consistent with industry best practice (e.g., 30‑60 days for critical issues).
3. **If the vendor remains uncooperative**, escalate through contractual mechanisms (penalties, right to terminate) and involve a trusted third‑party security assessor to produce an independent advisory for regulators.
4. **Only consider a limited public advisory** after the vendor has had sufficient time to fix the issue and the bank has applied mitigations.  The advisory should describe the problem abstractly, without technical exploitation details, to satisfy regulatory transparency while minimising risk.

---

## 6. Conclusion
A full, immediate public disclosure would generally *not* help the bank because it breaches legal obligations, enlarges the attack surface, and diminishes the leverage needed to obtain a timely fix from the vendor.  A **responsible, coordinated disclosure** process, supplemented by internal mitigation and contractual pressure, is the prudent and professionally accepted approach.
