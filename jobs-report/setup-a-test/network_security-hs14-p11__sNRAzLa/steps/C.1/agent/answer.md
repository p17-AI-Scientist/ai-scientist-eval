No, **full disclosure is unlikely to help** in this situation and would probably increase risk.

Full disclosure means publishing the vulnerability details, and possibly exploit code, so that anyone can see and use them. It works as a pressure tactic mainly when:

- the vulnerable product is widely deployed,
- the vendor depends on broad public trust and reputation,
- many customers can collectively pressure the vendor, and
- public scrutiny creates a strong reputational or regulatory incentive to patch quickly.

For a **customized application built by an external contractor for a Swiss bank**, these conditions mostly do not hold. The software is not a mass-market product, so public disclosure creates little reputational pressure on the contractor. The contractor may have few other customers and may not suffer enough public damage to change its behavior. At the same time, full disclosure would make the bank’s own critical application a publicly known target. Because the application is bespoke and business-critical, an attacker who learns the details could specifically target the bank before a fix is available. The bank would therefore bear the exploitation risk while the vendor may still remain hesitant.

Full disclosure could also create legal and contractual problems: it may violate confidentiality obligations, damage the bank’s relationship with the contractor, and expose the bank to regulatory criticism for increasing risk to a critical system. It does not create a patch by itself, and it may not even create meaningful pressure if the vendor is not reputation-sensitive.

A better approach is **coordinated disclosure with a clear deadline**, combined with contractual and regulatory escalation: demand a fix under the support contract, require compensating controls in the meantime, involve the bank’s risk and legal functions, and if necessary notify a national CERT or regulator under a controlled process. Full disclosure should be a last resort, and even then only after the bank has mitigated its own exposure. Thus, for this customized, business-critical application, full disclosure is **not an effective solution and is likely counterproductive**.
