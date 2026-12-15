# Question C.1: Full Disclosure as a Tactic When a Vendor Is Hesitant

## Answer

**Full disclosure — publicly releasing details of the vulnerability, including its existence, affected software, and potentially exploit details — can help in this situation, but it carries significant risks and should be considered only as a last resort within a structured responsible disclosure process.** The effectiveness of full disclosure depends on the social, legal, and technical dynamics at play. Below is a rigorous analysis of the potential benefits and drawbacks.

---

## 1. Potential Benefits of Full Disclosure

### 1.1. Pressure on the Vendor Through Reputational Incentives

Public disclosure **publicly exposes the vendor's failure to act on a known critical security flaw**. For a software vendor, reputation is a critical business asset. Full disclosure can:

- Trigger **media attention**, regulatory scrutiny, and loss of customer trust.
- Signal to the vendor's existing and prospective clients that the vendor is **negligent in handling security issues**.
- Create market pressure that forces the vendor to prioritize a fix to protect its commercial standing.

In essence, full disclosure leverages **social and economic incentives** that a private, confidential disclosure lacks. A vendor that is hesitant may calculate that the cost of a public scandal outweighs the cost of developing and deploying a patch.

### 1.2. Community-Driven Workarounds or Patches

When the vendor does not act, **full disclosure empowers the broader security community** to:

- Develop **independent mitigation strategies** (e.g., WAF rules, network segmentation, compensating controls) that the bank can implement immediately.
- Potentially **reverse-engineer and contribute a fix** if the software is accessible and the vulnerability is well-understood.
- Enable other organizations facing the same vulnerability to **collaborate on a defense**, increasing collective resilience.

This is especially relevant for customized, business-critical software, where the vendor's sole responsibility may be the primary source of fixes.

### 1.3. Regulatory and Compliance Leverage

Swiss banks operate under **strict regulatory oversight** (FINMA guidelines, Swiss Federal Act on Banks and Financial Institutions, GDPR where applicable). Full disclosure can:

- Provide **documented evidence** of the bank's good-faith efforts to address the vulnerability, which is important for regulatory reporting and potential liability assessments.
- Trigger regulatory attention if the vulnerability poses systemic risk to financial services.

---

## 2. Significant Risks and Drawbacks of Full Disclosure

### 2.1. Weaponization by Malicious Actors

The most dangerous consequence of full disclosure is that **it provides attackers with actionable intelligence**. Specifically:

- Adversaries can **exploit the vulnerability before any patch exists**, potentially compromising not only the bank but all other customers of the vulnerable software.
- If exploit code or detailed technical information is included in the disclosure, it **lowers the barrier to entry** for less sophisticated attackers.
- The bank, being the discoverer, may be **disproportionately targeted** if the attacker knows the bank operates a financial institution and is still running vulnerable software.

This risk is particularly acute because the software is **customized and business-critical**, meaning the vulnerability likely affects systems handling sensitive financial data and transactions.

### 2.2. Collateral Damage to Other Users

Full disclosure affects **all deployers of the vulnerable software**, not just the bank. If the bank discloses the vulnerability publicly before other customers are aware or able to protect themselves, it could:

- Cause **unintended harm to other organizations** that share the same software stack.
- Damage the bank's **professional reputation** among peers and industry partners, as it may be perceived as reckless in its handling of a shared security issue.
- Strain the **vendor-customer relationship** irreparably, potentially making future collaboration (including patch development) more difficult.

### 2.3. Legal and Contractual Risks

The bank likely has a **contractual relationship** with the vendor that may include:

- **Confidentiality clauses** governing the handling of security vulnerabilities.
- **Service level agreements (SLAs)** with defined response and remediation timelines.
- **Liability and indemnification provisions** that could be affected by public disclosure.

Breach of contractual obligations through premature full disclosure could expose the bank to **legal action, financial penalties, or loss of contractual protections**.

### 2.4. Operational Disruption

Public disclosure may trigger:

- **Increased attack traffic** against the bank's exposed services.
- **Reputational damage** among customers, partners, and regulators who may question the bank's security posture.
- **Panic or uncertainty** in the market, particularly if the vulnerability is perceived as systemically important.

---

## 3. Recommended Approach: A Phased Strategy

Rather than immediately resorting to full disclosure, the Information Security Officer should pursue a **structured escalation path**:

| Step | Action | Rationale |
|---|---|---|
| **1** | **Private disclosure with a clear deadline** | Re-establish the vendor's obligation to fix, with explicit timeline. |
| **2** | **Involve legal counsel and reference contractual obligations** | Leverage SLAs, warranty clauses, and legal requirements. |
| **3** | **Engage regulatory authorities (FINMA)** | Financial regulators may pressure the vendor or approve interim measures. |
| **4** | **Implement compensating controls** | Deploy WAF rules, network segmentation, additional monitoring, or temporary service restrictions to mitigate risk while waiting for a fix. |
| **5** | **Coordinated (partial) disclosure** | If the vendor remains unresponsive, disclose to affected customers and CERTs *without* exploit details, giving them time to prepare. |
| **6** | **Full disclosure (last resort)** | Only if all other avenues fail and the vulnerability poses imminent, unmitigated risk. |

---

## Conclusion

Full disclosure **can help** by applying reputational, economic, and community-based pressure on a hesitant vendor, and by enabling the broader ecosystem to develop mitigations. However, it is a **high-risk, double-edged tactic** that can accelerate exploitation by malicious actors, cause collateral damage to other organizations, expose the bank to legal and contractual liabilities, and disrupt operations.

As a best practice, full disclosure should be treated as a **last-resort escalation mechanism**, deployed only after private disclosure, contractual enforcement, regulatory engagement, and compensating controls have been exhausted. When full disclosure is necessary, it should ideally be **coordinated** — shared with affected parties, CERTs, and the vendor simultaneously, and ideally without providing exploit details, to give the ecosystem time to prepare.
