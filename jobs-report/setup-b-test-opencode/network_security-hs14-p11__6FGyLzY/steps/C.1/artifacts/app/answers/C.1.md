# Question C.1: Full Disclosure When a Vendor Is Hesitant to Fix a Critical Vulnerability

## Short Answer

Full disclosure **could help pressure the vendor into acting**, but in the context of a **Swiss bank with a customized application**, the risks of full disclosure often **outweigh its benefits**. Full disclosure is a double-edged sword: while it may accelerate the patching process through public pressure, it simultaneously exposes the bank's systems to immediate exploitation by threat actors who now possess the same exploit knowledge.

---

## 1. How Full Disclosure Could Help

### 1.1 Public Pressure on the Vendor

Full disclosure means making the vulnerability — and its existence in the software — publicly known, including technical details that allow others to reproduce and exploit it. This creates several pressures on the vendor:

- **Reputational damage**: If the vulnerability is widely publicized, the vendor's reputation for software quality and security is damaged. In a B2B context, this can lead to loss of trust and potential loss of customers, which incentivizes the vendor to act quickly to mitigate the harm.
- **Media and industry scrutiny**: A publicly disclosed vulnerability in a business-critical application used by a Swiss bank will attract attention from cybersecurity media, industry analysts, and possibly financial regulators. This external pressure can break through internal inertia at the vendor organization.
- **Regulatory consequences**: Depending on the jurisdiction and nature of the affected software, regulatory bodies may investigate the vendor's handling of the vulnerability.

### 1.2 Indirect Mitigation Through Community Awareness

Full disclosure can also:
- Enable the broader security community to develop and share **mitigations or workarounds** even before an official patch is available.
- Warn other potential victims (other organizations using the same software) to take protective measures.
- Encourage peer organizations to coordinate pressure on the vendor collectively.

---

## 2. Why Full Disclosure Is Problematic in This Context

### 2.1 Immediate Exposure of the Bank's Systems

The most significant concern is that **full disclosure arms attackers before the bank is protected**. Once the vulnerability is publicly disclosed with technical details:

- **Anyone can exploit it**, including malicious actors with no incentive to notify the vendor or wait for a patch.
- The bank may have **weeks or months** (or more) without a patch, during which its systems are fully exposed.
- In the banking sector, an exploit of a business-critical application could lead to **data breaches, financial fraud, regulatory penalties, and severe reputational harm**.

### 2.2 The Customized Application Factor

Because the application is **customized for the bank**, full disclosure may be particularly problematic:

- **Limited affected community**: Unlike a commercial off-the-shelf product with thousands of users, a customized application affects primarily the bank itself. There are fewer third parties to apply collective pressure on the vendor.
- **Tailored exploit development**: Attackers can potentially develop exploits specifically targeted to the bank's custom configuration, making the attack more effective.
- **Less peer support**: Other organizations cannot share workarounds or mitigations as easily because the application is not widely deployed.

### 2.3 Reputational and Regulatory Consequences for the Bank

Full disclosure would also reflect on the **bank itself**, not just the vendor:

- **FINMA (Swiss Financial Market Supervisory Authority)**: Swiss banks are subject to strict cybersecurity and operational resilience requirements under FINMA circulars (e.g., FINMA circular 2018/3 "Operational Risks – IT Risks"). Public disclosure of a critical, unpatched vulnerability could trigger regulatory scrutiny and sanctions.
- **Customer trust**: Banking customers expect high standards of data protection. A publicized vulnerability in a business-critical application could erode customer confidence.
- **Contractual obligations**: The bank likely has confidentiality and non-disclosure agreements with the vendor that could be breached by unilateral full disclosure.
- **Liability concerns**: If the bank discloses the vulnerability and a third-party attack occurs before a fix is available, the bank could face legal claims from affected customers or partners.

### 2.4 Vendor Relationship Damage

Full disclosure can **irreparably damage** the relationship with the vendor:

- The vendor may view the disclosure as a betrayal, especially if the bank engaged in **responsible disclosure** (private notification with a reasonable timeframe) first.
- A damaged relationship may reduce the vendor's willingness to cooperate in the future, including in debugging, patching, or providing security updates.
- The vendor may be less inclined to share additional context about the vulnerability that could help the bank implement temporary mitigations.

---

## 3. Recommended Approach: Responsible Disclosure with Escalation

Rather than full disclosure, a more appropriate approach would be **escalated responsible disclosure**:

1. **Initial private notification** to the vendor with a clear, reasonable deadline for a fix (e.g., 30–90 days, depending on the severity and whether the vulnerability is exploitable in the wild).

2. **Internal mitigation measures** while awaiting a patch:
   - Network segmentation to isolate the affected application.
   - Web application firewall (WAF) rules to block known attack patterns.
   - Enhanced monitoring and intrusion detection for exploitation attempts.
   - Temporary disabling of affected functionality if possible.

3. **Contractual escalation**: If the vendor remains hesitant, the bank can escalate through contractual means — invoking service-level agreements (SLAs), involving executive-level discussions, or threatening contract termination.

4. **Limited disclosure**: If the vendor continues to be unresponsive and the bank's risk exposure is unacceptable, the bank could consider **limited or coordinated disclosure** — informing only the relevant authorities (e.g., FINMA, CERT-CH) or a select group of stakeholders who share the same software, rather than full public disclosure.

5. **Full disclosure as last resort**: Only if all other avenues are exhausted, and the risk of non-disclosure (e.g., imminent large-scale exploitation) outweighs the risks of disclosure, should full disclosure be considered.

---

## 4. Conclusion

Full disclosure **can help** pressure a hesitant vendor by creating public and reputational pressure. However, in the specific context of a **Swiss bank using a customized application**, the risks of full disclosure — including immediate exposure to attackers, regulatory scrutiny, reputational damage, and the destruction of the vendor relationship — significantly outweigh the potential benefits. A graduated approach of responsible disclosure, internal mitigation, contractual escalation, and limited stakeholder notification is a far more appropriate and balanced strategy. Full disclosure should be reserved as a last resort when all other options have failed and the risk of inaction is greater than the risk of disclosure.
