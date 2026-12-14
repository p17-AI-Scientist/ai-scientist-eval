# Question C.1 — Full Disclosure When a Vendor Is Hesitant

## Answer

**Full disclosure — the practice of publicly revealing the details of a vulnerability without prior coordination with the vendor — may provide some pressure on a hesitant vendor, but it carries significant and often unacceptable risks in the context of a Swiss bank. Whether it "helps" depends on which stakeholder and which dimension is considered; however, for a regulated financial institution, the risks typically outweigh the benefits, making full disclosure a **last resort** rather than a preferred strategy.**

---

## 1. How Full Disclosure Could Help

### 1.1 Public and Reputational Pressure on the Vendor

If the vendor is hesitant to fix the vulnerability (due to cost, resource constraints, denial of the flaw, or underestimation of the risk), public disclosure can create **reputational and commercial pressure** that forces action:

- A widely published vulnerability report, especially one that reaches cybersecurity media, regulatory bodies, and the vendor's customer base, makes it costly for the vendor to remain passive.
- Other customers of the same software may discover they share the same risk, creating a **collective action dynamic** — the vendor can no longer ignore a single complaint.
- Negative publicity may damage the vendor's market position, creating a business imperative to release a patch.

In this sense, full disclosure shifts the vendor's calculus: **the cost of inaction (reputational damage, churn, potential litigation) exceeds the cost of fixing the vulnerability**.

### 1.2 Catalyzing Independent Mitigations

Public disclosure can enable the broader security community to contribute:

- Independent researchers may develop **workarounds, patches, or detection signatures** that the vendor has been too slow to produce.
- Competing vendors or open-source security tools may incorporate mitigations (e.g., updated signatures in IDS/IPS systems, hardening guides).
- Other customers of the same software may pool resources to demand a fix or commission a third-party patch.

### 1.3 Regulatory and Legal Leverage

Public disclosure can escalate the matter to regulators or legal authorities:

- In Switzerland, FINMA (Federal Financial Market Supervisory Authority) has cybersecurity and operational risk requirements (Circular 2008/9 "Operational Risks – Insurance Companies", updated guidance for banks). Publicly known vulnerabilities in critical systems may trigger regulatory scrutiny.
- The bank can cite the public disclosure as evidence that the vendor has failed in its contractual obligation to deliver secure software, potentially supporting **contractual remedies or litigation**.

---

## 2. Why Full Disclosure Is Problematic for a Swiss Bank

### 2.1 Immediate Weaponization by Threat Actors

The most serious concern is that full disclosure **hands adversary actors a complete, weaponizable exploit** before a fix exists:

- Detailed vulnerability disclosures (including PoC code, attack vectors, affected configurations) enable **rapid exploitation** by any threat actor — not just sophisticated APTs, but also automated botnets and cybercriminals.
- A bank is a **high-value target**. An unpatched critical vulnerability in a business-critical application creates a door that can be exploited immediately and at scale.
- The **risk window** between disclosure and patching — potentially weeks or months if the vendor remains hesitant — exposes the bank to real and imminent danger.

For a critical financial institution, accepting an immediate and measurable increase in risk is generally an **unacceptable trade-off** for the possibility of pressuring the vendor.

### 2.2 Reputational and Business Risk to the Bank

Full disclosure implicates the bank itself:

- Public disclosure reveals that the bank operates a business-critical application with a **known critical vulnerability**, which undermines confidence among customers, investors, and partners.
- The bank may be perceived as **negligent** — the vulnerability was discovered during penetration testing, meaning the bank knew about it and chose to publish rather than pursue remediation through other means.
- In the banking sector, **customer trust is a primary asset**. A public scandal over a critical unpatched vulnerability can cause reputational damage far exceeding the cost of a vendor fix.

### 2.3 Regulatory and Compliance Consequences

Swiss banks operate under strict regulatory frameworks:

- FINMA requires banks to maintain **adequate cybersecurity controls** and manage operational risks. A publicly disclosed critical vulnerability in a business-critical system may be interpreted as a **regulatory failure** — evidence that the bank's risk management and vendor management processes are inadequate.
- If the bank is subject to GDPR-like provisions under Swiss data protection law (FADP/DSG) or cross-border data transfer rules, a breach exploiting the vulnerability could trigger **notification obligations and penalties**.
- Auditors may raise the issue in **external audit reports**, and the bank's insurance providers (cyber insurance) may question whether appropriate measures were taken.

### 2.4 Limited Leverage Over a Customized Software Vendor

In the context of a **customized application provided by an external contractor**, full disclosure has weaker leverage than in open-source or mass-market software:

- The vendor is an **external contractor** with a commercial relationship. The bank's leverage lies in the **contractual relationship** (service-level agreements, penalties, termination rights), not in public opinion.
- A full disclosure may **destroy the business relationship** without guaranteeing a fix — the vendor may simply walk away, leaving the bank with an abandoned critical application.
- If the vendor is small, public pressure may cause it to **cease operations** entirely, creating a total service disruption.

### 2.5 The Customized Nature Reduces Community Benefit

Because the software is **customized** (not a mass-market product), the pool of potential independent mitigators is very small:

- The customization may mean the vulnerability is only present in the bank's specific deployment, so public disclosure benefits very few.
- The vendor's hesitation is the **primary bottleneck**, and community patches may not address the custom components.

---

## 3. Recommended Alternative Approach

Given the risks of full disclosure, the Information Security Officer should consider the following alternatives, possibly in escalating sequence:

1. **Escalate within the vendor relationship** — engage senior management of the contractor, invoke contractually defined security obligations, and request an emergency patch with defined timelines.

2. **Invoke contractual remedies** — if the vendor is a contracted party, the contract likely contains clauses related to security obligations, incident response timelines, and service-level agreements. The bank can enforce these through contractual pressure, penalties, or the threat of termination.

3. **Engage regulators discreetly** — consult FINMA or a trusted third-party cybersecurity consultant to understand regulatory expectations and explore whether regulatory pressure can be applied **without public disclosure**.

4. **Implement compensating controls** — deploy network segmentation, additional monitoring, WAF rules, or other mitigating controls to reduce the attack surface while the vendor works on a fix.

5. **Responsible (coordinated) disclosure** — if the vendor remains unresponsive, a **private disclosure** to relevant authorities, industry information-sharing groups (e.g., FS-ISAC), or other affected parties may create pressure without the risks of full public disclosure.

6. **Full disclosure as a last resort** — only if all other avenues are exhausted and the vulnerability poses an imminent, severe threat that cannot be mitigated by other means.

---

## 4. Conclusion

Full disclosure can theoretically help by applying public pressure and catalyzing community-driven mitigations. However, in the context of a **Swiss bank** with a **business-critical customized application**, the **risks of immediate weaponization, regulatory exposure, reputational damage, and contractual breakdown far outweigh the potential benefits**. Full disclosure is a **high-risk, last-resort option** and should only be considered after all contractual, regulatory, and compensating-control avenues have been exhausted. The bank's primary strategy should focus on **escalating the vendor relationship through contractual and regulatory channels while implementing compensating controls** to protect its systems.
