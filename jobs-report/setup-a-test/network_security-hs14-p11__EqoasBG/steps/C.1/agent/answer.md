# Question C.1: Will Full Disclosure Help?

**Short answer:** Full disclosure is unlikely to be the right way to solve this problem and will often make the bank’s risk worse before it gets better. It can increase pressure on the vendor, but for a business-critical customized banking application it is usually not a reliable or acceptable fix.

## Reasoning

1. **Full disclosure creates immediate attacker opportunity**
   - Full disclosure publishes the vulnerability details, often including enough information to exploit it.
   - The bank’s application is business-critical and customized. If the vulnerability becomes public before a patch and compensating controls are in place, the bank becomes a visible, high-value target.
   - Attackers can move faster than a hesitant vendor, especially where the bank cannot easily modify the contractor’s code.

2. **It does not guarantee a timely fix**
   - A hesitant vendor may react with legal denial, delay, or reputational countermeasures rather than with a rapid patch.
   - The bank cannot assume that public pressure produces a correct and tested fix. For business-critical banking software, an urgent, poorly tested patch can itself cause outages or introduce new weaknesses.

3. **Contractual and regulatory exposure**
   - The bank has confidentiality, outsourcing, and operational-risk obligations. Publicly disclosing a vulnerability in contractor-provided software may breach contracts or create liability.
   - Financial regulators generally expect controlled remediation and risk management, not public escalation that increases exposure. Full disclosure could itself be treated as an operational-risk event.

4. **It may damage the relationship needed to fix the problem**
   - The bank needs the contractor’s cooperation: source-code access, testing, patching, and assurance. A public disclosure can make that cooperation harder.
   - Coordinated disclosure—privately notifying the vendor with a clear deadline, technical evidence, and escalation path—is more likely to preserve the relationship while still applying pressure.

5. **When could it help?**
   - Full disclosure can be a last-resort pressure tactic if the vendor is unresponsive, the vulnerability is already being exploited or is likely to become public, and the bank has already deployed compensating controls.
   - Even then, **coordinated disclosure** is preferable: agree on a disclosure timeline, notify the vendor, prepare mitigations, and involve regulators/legal counsel as appropriate.

## Conclusion

For this Swiss bank, full disclosure is **not a good primary solution**. It may pressure the vendor, but it simultaneously exposes a business-critical system to attackers and creates contractual, regulatory, and operational risks. The bank should first use contractual escalation, coordinated disclosure with a deadline, compensating controls (network segmentation, monitoring, access restrictions, WAF rules), and, if necessary, legal and regulatory channels. Full disclosure should be considered only as a carefully controlled last resort after mitigations are in place.
