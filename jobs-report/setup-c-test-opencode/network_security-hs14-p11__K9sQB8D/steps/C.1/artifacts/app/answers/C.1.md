# Question C.1 – Full Disclosure (1 point)

**Prompt:** *If the vendor of this software is hesitant in fixing the vulnerability, will a full disclosure help you? Explain.*

---

## Answer
A **full public disclosure** is **unlikely to help** the bank in the short term and can even be detrimental for several reasons:

1. **Exposure of the Attack Surface**
   * Publishing the details makes the vulnerability visible to all threat actors, including those who may have not yet discovered it.  The window of exploitation widens immediately, increasing the risk to the bank’s own systems before a fix is available.
2. **Regulatory and Legal Obligations**
   * As an Information Security Officer, you are bound by Swiss banking regulations (FINMA, GDPR‑ish data‑protection rules) to protect customer data.  Deliberately exposing a critical weakness without a mitigation plan could be interpreted as negligence and may lead to regulatory sanctions.
3. **Leverage Over the Vendor**
   * While a disclosed flaw can pressure the vendor to act, the bank has stronger contractual and legal tools (e.g., service‑level‑agreement penalties, right to terminate, or invoking “force‑majeure” clauses) that do not require public exposure.  Using legal pressure preserves confidentiality and limits the attacker’s advantage.
4. **Availability of Mitigations**
   * Until the vendor releases a patch, the bank must rely on **temporary controls** (network segmentation, application‑level firewalls, intrusion‑detection signatures, or a compensating control such as a Web‑Application Firewall rule).  These controls can be communicated privately to the security community or to the vendor without a full public announcement.
5. **Reputational Impact**
   * A public disclosure could tarnish the bank’s reputation, suggesting that it operates insecure software.  This may erode customer trust and affect market perception.

### When Disclosure Might Be Beneficial
A full disclosure could become advantageous **only after**:
* The vendor has refused to patch **and** contractual remedies have been exhausted.
* The bank has implemented robust mitigations that reduce the exploitability to a negligible level.
* The disclosure is coordinated with an industry‑wide responsible‑disclosure program (e.g., CERT) to ensure that other affected parties can act before the details become public.

Even in that scenario, the preferred approach is a **coordinated disclosure** (private notification to the vendor, a reasonable time‑frame for remediation, then a joint public advisory).  This balances pressure on the vendor with the duty to protect the bank and its customers.

---

## Conclusion
A full public disclosure, in the context of a hesitant vendor, would **not help** the bank because it raises the immediate risk, may violate regulatory duties, and provides a weaker lever than contractual enforcement.  The prudent course is to pursue **private, coordinated disclosure** together with interim mitigations and, if necessary, legal escalation against the vendor.
