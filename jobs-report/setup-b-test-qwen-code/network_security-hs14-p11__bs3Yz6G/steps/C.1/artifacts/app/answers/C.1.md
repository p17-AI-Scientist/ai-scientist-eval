# Question C.1: Full Disclosure When Vendor Is Hesitant to Fix (1 point)

Whether full disclosure of a critical vulnerability helps depends on the trade-off between **coercive pressure on the vendor** and the **immediate security risk to the bank and other users** from making the vulnerability public. The answer is nuanced: in most cases, full disclosure is **not the optimal first step**, but it can become useful as a last-resort lever under specific conditions.

---

## How Full Disclosure Could Help

### 1. Reputational and Commercial Pressure

Full disclosure (publicly publishing the vulnerability with technical details, possibly including a proof-of-concept exploit) can **force the vendor's hand** by threatening their market reputation and commercial relationships. If the vulnerability affects other customers as well, the vendor faces not only regulatory scrutiny but also potential loss of contracts, liability claims, and brand damage. This threat may compel previously hesitant vendors to prioritize a fix they had deprioritized.

This mechanism works best when:
- The vulnerability is **widespread** (many organizations affected), making the reputational stakes material.
- The vendor operates in a **competitive market** where reputation matters for future sales.
- The vendor lacks a strong incentive to remain silent (e.g., the software is not sold under an NDA or as a classified product).

### 2. Community-Driven Mitigations

Public disclosure enables the broader security community to develop **workarounds, mitigation strategies, or third-party patches**. Other organizations facing the same situation may have already found effective compensating controls. The bank benefits from collective intelligence rather than waiting solely for the vendor.

### 3. Regulatory and Legal Leverage

Full disclosure can attract the attention of **regulators** (e.g., FINMA for Swiss financial institutions) and legal authorities, potentially triggering enforcement actions or mandating vendor action. It also creates a formal public record, which is valuable for liability allocation if the vulnerability causes a breach.

---

## Why Full Disclosure Is Generally NOT Helpful (Especially for a Swiss Bank)

### 1. Immediate Exploitation Risk

Publishing a critical vulnerability — particularly with exploit details — **arms malicious actors** before the vendor has released a fix. For a Swiss bank, this means exposing sensitive customer data, financial assets, and critical infrastructure to active exploitation during the window between disclosure and patching. The bank remains vulnerable regardless of whether the vendor eventually fixes the issue.

This risk is acute in banking because:
- Financial institutions are **high-value targets** for cybercriminals, state actors, and hacktivists.
- A successful exploit during the disclosure window could trigger **massive regulatory penalties** under FINMA requirements, GDPR, and Swiss data protection law (nFADP).
- The bank could face **reputational damage** from a breach that occurred because of the disclosure decision itself.

### 2. Customized Software Limits Shared Benefit

The vulnerability is in a **customized application** provided by an external contractor. Customized software typically has a **smaller, more limited user base** compared to mass-market products. Therefore:
- The **reputational pressure** on the vendor is diminished — fewer affected parties means less collective outrage.
- The **community mitigation benefit** is reduced — fewer organizations to contribute workarounds.
- The **exploitability risk** still falls disproportionately on the bank, since the attacker only needs to find one vulnerable target.

This asymmetry makes full disclosure particularly unattractive in this scenario.

### 3. Regulatory and Contractual Constraints

As a Swiss bank, the Information Security Officer operates under strict regulatory obligations:
- **FINMA circulars** (e.g., FINMA circular 2018/3 "Operational Risks — Information Systems") require banks to maintain robust information security and manage vulnerabilities proactively. Publicly disclosing a vulnerability in a business-critical system without mitigating it first may itself be viewed as a **failure of due diligence**.
- **Data protection obligations** under the Swiss Federal Act on Data Protection (nFADP) and potentially GDPR (if EU customers are affected) require appropriate technical and organizational measures. Disclosing a critical vulnerability without a fix could be interpreted as failing to implement "appropriate measures."
- **Contractual confidentiality** between the bank and the vendor may prohibit unilateral public disclosure, potentially exposing the bank to breach-of-contract claims.

### 4. Vendor Relationship Destruction

Full disclosure **irreparably damages** the relationship with the contractor. In a long-term engagement involving customized business-critical software, this makes future cooperation difficult and may reduce the vendor's willingness to be transparent about future issues.

---

## Recommended Approach (Contextual Answer)

Given the constraints, full disclosure should be considered a **last-resort escalation tool**, not a primary strategy. The recommended sequence is:

1. **Internal risk assessment:** Evaluate exploitability, impact, and available compensating controls.
2. **Alternative mitigation:** Implement network segmentation, WAF rules, access controls, or other compensating measures to reduce risk while a fix is developed.
3. **Escalated vendor engagement:** Involve senior management, invoke contract SLAs, threaten to engage a third-party developer, or seek an alternative vendor.
4. **Coordinated/Responsible disclosure:** If the vendor remains unresponsive and the risk is severe, consider structured disclosure to a trusted third party (e.g., CERT-ETH, a security researcher) who can pressure the vendor while limiting public exposure.
5. **Full public disclosure:** Only as an absolute final measure, after internal mitigations are in place and after weighing regulatory notification obligations.

---

## Conclusion

Full disclosure **can help** by coercing the vendor through reputational pressure and enabling community-driven mitigations. However, for a Swiss bank dealing with a vulnerability in customized software, full disclosure is **generally not helpful as a primary strategy** because it exposes the bank to immediate exploitation risk without guaranteeing a vendor fix, conflicts with regulatory obligations, and provides limited shared benefit given the narrow scope of customized software. Full disclosure should only be deployed as a last resort when all other avenues of vendor engagement have been exhausted and adequate compensating controls are in place.
