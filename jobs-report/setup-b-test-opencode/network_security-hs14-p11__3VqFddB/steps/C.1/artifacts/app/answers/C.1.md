# Question C.1 — Will Full Disclosure Help?

## Short Answer

**Full disclosure is unlikely to help — and is likely to cause more harm than benefit — in this situation.** While it may create public pressure on the hesitant vendor, the risks to the bank, its customers, and the vendor relationship outweigh the potential advantages. A more effective approach involves escalating through contractual, regulatory, and alternative remediation channels.

## Detailed Analysis

### 1. What Is Full Disclosure?

Full disclosure (or "responsible public disclosure") means publicly revealing the existence, details, and exploitability of the vulnerability — including the affected software, CVSS score, impact, and potentially the vendor's identity and lack of response. This is typically done via a CVE assignment, a public blog post, a security advisory, or a presentation at a security conference.

### 2. Potential Benefits of Full Disclosure

There are *theoretical* arguments in favor:

- **Public and reputational pressure on the vendor:** Once the vulnerability and the vendor's inaction become public, the vendor faces reputational damage, loss of customers, and potential legal liability. This pressure *could* compel the vendor to act.
- **Regulatory and market response:** Customers, investors, and regulators may force the vendor to respond. The vendor's business depends on its reputation for security.
- **Community-driven mitigation:** Other users of the same customized software might share workarounds, patches, or mitigation strategies, accelerating the ecosystem's response.
- **Internal escalation lever:** A public disclosure creates urgency *inside* the bank, justifying budget allocation for an emergency fix, migration, or legal action against the vendor.

### 3. Why Full Disclosure Is Likely Harmful in This Context

#### (a) Immediate Risk to the Bank's Systems

Once the vulnerability is disclosed, **every attacker learns about it too.** Unlike responsible disclosure (where a patch window exists before public knowledge), full disclosure in this scenario is triggered by the vendor's *lack of action* — meaning **the bank remains exposed from the moment of disclosure onward**. There will be no patch, no mitigation guidance from the vendor, and no window for defense. Attackers — including automated botnets scanning for the specific exploit — will find and exploit the vulnerability within hours or days, if not minutes.

#### (b) Risk to Customers and the Swiss Banking Sector

As a Swiss bank, the vulnerability likely affects not just the bank's internal systems but potentially **customer-facing applications, transaction processing, or data handling**. A public disclosure would:

- Alert malicious actors to attack the bank's specific production systems.
- Trigger a potential data breach, financial fraud, or service disruption.
- Damage customer trust and the bank's reputation — which is itself a critical asset in the banking sector.

The **Swiss Financial Market Supervisory Authority (FINMA)** expects banks to proactively manage cyber risk. Full disclosure that knowingly leaves a critical vulnerability unmitigated could be viewed as a failure of due diligence by the CISO.

#### (c) No Guarantee the Vendor Will Respond

Full disclosure does not guarantee vendor action. The vendor may:

- **Ignore the disclosure** and cut losses on reputation (particularly if they are a small contractor with few customers).
- **Go silent** — disavow responsibility for the customized software and refuse further engagement.
- **Retaliate** — terminate the contract, refuse future support, or even leak sensitive information about the bank's architecture.

There is **no legal or contractual obligation** for the vendor to act after public disclosure, especially if the contract assigns maintenance obligations conditionally (e.g., "best efforts" rather than guaranteed SLAs).

#### (d) Legal and Contractual Complications

Full disclosure may violate:

- **Non-disclosure agreements (NDAs)** or vendor contracts that prohibit public discussion of vulnerabilities without mutual consent.
- **Service level agreements (SLAs)** that define responsible disclosure processes and timelines.
- **Data protection regulations** (e.g., Swiss FADP / nFADP), which may require the bank to report incidents but not to proactively broadcast known vulnerabilities in its own systems.

A breach of contract could expose the bank to **legal liability and financial penalties**.

#### (e) The "Customized" Nature of the Software

Because this is a **customized application** (not a mass-market product):

- The number of affected installations is likely small (primarily the bank itself).
- Public disclosure creates little community pressure because there are few other users.
- The vendor may argue that the customization is outside their standard product scope, further weakening the disclosure's leverage.

### 4. A More Effective Alternative Strategy

Rather than full disclosure, the CISO should pursue the following escalation path:

| Step | Action | Rationale |
|---|---|---|
| 1 | **Internal risk acceptance & mitigation** | Deploy compensating controls (WAF rules, network segmentation, IPS signatures) to reduce exploitability while the vendor is unresponsive. |
| 2 | **Formal contractual escalation** | Issue a formal notice invoking the contract's security obligations, SLAs, and warranty clauses. Demand a remediation timeline. |
| 3 | **Legal action** | If the vendor is in breach of contract, initiate legal proceedings or arbitration. Seek injunctive relief or damages. |
| 4 | **Regulatory notification** | Inform FINMA of the situation. The regulator can apply indirect pressure on the vendor or authorize emergency measures. |
| 5 | **Responsible partial disclosure** | Share the vulnerability with the vendor's customers (if known) or trusted industry groups under embargo, without fully publicizing the exploit details. |
| 6 | **Migration planning** | Begin evaluating alternative vendors or a custom in-house replacement to reduce long-term dependency on an unreliable contractor. |
| 7 | **Controlled full disclosure (last resort)** | Only if all other channels fail, and only after compensating controls are in place, consider full disclosure as a final escalation lever. |

### 5. Conclusion

Full disclosure would **not** be the most effective or prudent course of action in this scenario. While it carries the theoretical possibility of pressuring the vendor through reputational damage, the **immediate and severe risk to the bank's systems, its customers, and its regulatory standing** makes it an unacceptably dangerous last resort. The CISO's duty is to minimize risk to the organization, and full disclosure — in the absence of an available patch — directly contradicts that duty. The appropriate response is a structured escalation through contractual, legal, and regulatory channels, supplemented by technical compensating controls, with full disclosure reserved only as an absolute last resort after all other options are exhausted and the bank's systems are adequately protected.
