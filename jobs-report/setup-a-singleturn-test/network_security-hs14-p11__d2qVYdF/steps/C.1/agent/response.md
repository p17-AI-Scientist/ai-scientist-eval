

**Answer to C.1**

No, full disclosure will likely **not help** the bank and is generally considered a counterproductive strategy in this scenario. While public pressure can sometimes force a hesitant vendor to act, the immediate and long-term risks to a financial institution far outweigh the potential benefits. The reasoning is as follows:

1. **Immediate Exploitation Risk & Loss of Control:** Full disclosure publishes the technical details of the vulnerability publicly. This hands malicious actors a ready-made exploit blueprint, drastically shortening the time window between discovery and active exploitation. For a business-critical banking application, this threatens system availability, data integrity, and confidentiality before a patch can be developed and deployed. The bank loses control over the incident timeline.

2. **Exposure of Proprietary Business Logic:** Because the application is *customized* for the bank, full disclosure could inadvertently reveal sensitive architectural details, proprietary workflows, or unique integration points. Attackers could use this information not only to exploit the known vulnerability but also to map the bank's internal security controls and design targeted, multi-vector attacks against other systems.

3. **Regulatory & Reputational Consequences:** Swiss banks operate under strict regulatory frameworks (e.g., FINMA directives, nFAD, and data protection laws). A publicly disclosed vulnerability is typically classified as a security incident or breach, triggering mandatory reporting obligations, potential audits, and regulatory fines. Furthermore, public exposure damages customer trust and the bank's brand reputation, which in finance is a critical asset.

4. **Deterioration of Vendor Relationship:** While public shaming might pressure the vendor, it often damages the commercial partnership irreparably. The vendor may respond defensively, delay patching to mitigate their own legal liability, charge premium emergency consulting fees, or even terminate the support contract. Losing vendor support for a customized, business-critical system creates severe operational and compliance risks.

**Recommended Alternative:** Instead of full disclosure, the bank should pursue **responsible disclosure** combined with contractual enforcement. The bank should formally escalate the issue through vendor management, cite breach of service-level agreements (SLAs) or security clauses, and request an emergency patch. If the vendor remains unresponsive, the bank can coordinate with a financial sector ISAC (Information Sharing and Analysis Center) or the national CERT (SwissCERT) to apply coordinated pressure while maintaining confidentiality until a mitigation or patch is deployed.

**Conclusion:** Full disclosure shifts incident control to the public domain, amplifies attack surface, and triggers regulatory/reputational damage. Responsible disclosure and legal/contractual escalation provide a structured, low-visibility path to resolution that aligns with the risk management standards expected of a Swiss bank.