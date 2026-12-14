# Question C.1 — Customized Software (1 point)

**Question:** If the vendor of this software is hesitant in fixing the vulnerability, will a full disclosure help you? Explain.

**Answer:** Full disclosure will generally **not help the bank** and is likely to cause more harm than good. While public disclosure creates pressure on a reluctant vendor, it carries severe risks that make it an inadvisable strategy for the bank's Information Security Officer. The following analysis examines both the potential benefits and, more importantly, the detriments from the bank's perspective.

---

## Potential Benefits of Full Disclosure

A full (public) disclosure could offer one primary advantage:

- **Reputational pressure on the vendor:** Public exposure of the vendor's negligence in fixing a critical vulnerability in their product could motivate them to act. Other customers of the same software — and the vendor's reputation in the market — would be at stake. The threat of losing clients and facing public criticism could break the vendor's hesitation.

However, this benefit is **outweighed by the significant risks**, as detailed below.

---

## Risks and Detriments to the Bank

### 1. Immediate Exploitation Window

A full disclosure without an available patch creates an **immediate attack window**. Attackers — including both opportunistic criminals and state-sponsored threat actors — will study the disclosed vulnerability, develop exploits, and begin scanning for vulnerable instances. Since the bank's application is **business-critical** and runs on systems that hold sensitive financial data, the bank (and its customers) become prime targets during the period between disclosure and patch availability. This is a direct, tangible harm that the bank cannot control once the disclosure is made public.

### 2. Harm to Other Customers

The customized application is used by other entities as well. A full disclosure exposes **all users of the software** to immediate exploitation before any patch is available. The bank, as a responsible security professional, has an ethical obligation not to endanger other organizations — including potentially other financial institutions or entities handling sensitive data — by revealing a critical vulnerability without a mitigation path.

### 3. Regulatory and Legal Consequences

As a Swiss bank, the institution is subject to strict regulatory requirements:
- The **Swiss Financial Market Supervisory Authority (FINMA)** mandates that banks implement adequate cybersecurity measures and protect customer data (see FINMA circulars on IT outsourcing and operational risk).
- The **Swiss Federal Act on Data Protection (nFADP)** requires organisations to take reasonable technical and organisational measures to protect personal data against unauthorized access.

Full disclosure of a critical vulnerability in the bank's own systems **before a fix is available** would likely be interpreted by regulators as a failure to adequately protect customer data — even though the bank discovered the issue during pen testing. The bank could face regulatory sanctions, fines, and increased scrutiny. Additionally, the bank could face **civil liability** from customers whose data is compromised as a result of the disclosure-induced exploitation.

### 4. Reputational Damage to the Bank

Customers expect their bank to be secure. A public announcement that the bank's core business application has a critical vulnerability — and that the bank chose to reveal it without a fix in place — would damage customer trust. Competitors, media, and the public may perceive the bank as a **poor cybersecurity operator** rather than a proactive defender, regardless of the nuance that the vulnerability belongs to a third-party vendor.

### 5. Loss of Negotiation Leverage

Once a vulnerability is fully disclosed, the bank loses its primary leverage against the hesitant vendor. The issue is no longer a private matter — it is public knowledge. The vendor may feel less urgency to respond because the reputational damage has already occurred, and the bank has no remaining bargaining power.

---

## Better Alternatives to Full Disclosure

The Information Security Officer has several more effective options:

1. **Coordinated (responsible) disclosure:** Share the vulnerability details with the vendor under a time-bound agreement, allowing the vendor to develop and test a patch privately. The bank can set a reasonable deadline (e.g., 90 days) after which partial disclosure — without exploit details — may be made.

2. **Escalation through contractual/legal channels:** The bank has a vendor contract and can invoke service-level agreements (SLAs), warranty provisions, or legal remedies. Under Swiss law (Code of Obligations), a vendor may be in breach of contract for failing to deliver secure software.

3. **Regulatory pressure:** The bank can report the issue to FINMA, which may encourage the vendor to act, especially if the vulnerability affects other regulated entities.

4. **Interim mitigations:** The bank can implement compensating controls — network segmentation, application whitelisting, enhanced monitoring, Web Application Firewall (WAF) rules, or access restrictions — to reduce the risk of exploitation while the vendor develops a fix.

---

## Conclusion

Full disclosure is **unlikely to help the bank** and would likely cause significant and irreversible harm — to the bank, its customers, and other software users. While public pressure could motivate the vendor, the creation of an immediate exploitation window, regulatory risk, reputational damage, and loss of negotiation leverage make full disclosure an imprudent course of action. The Information Security Officer should pursue **coordinated disclosure, contractual/legal escalation, and interim compensating controls** instead.
