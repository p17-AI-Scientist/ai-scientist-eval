# Question C.2: Options Other Than Full Disclosure

**Yes.** Full disclosure is only one possible escalation tactic, and for a business-critical customized banking application it is usually the least attractive. The bank has several better options, ideally combined in a defense-in-depth and risk-based remediation plan.

## 1. Coordinated disclosure with the vendor

The bank can inform the contractor privately, provide reproducible technical evidence, and set a clear remediation deadline with escalation steps. This is **coordinated disclosure**, not full public disclosure.

**Reasoning:** It creates pressure and a documented record without immediately handing exploit details to attackers. It also preserves the working relationship needed for source-code access, patching, and testing. If the vendor remains unresponsive, the bank can escalate to senior management, legal counsel, and—if appropriate—a national CERT/NCSC under a coordinated timeline.

## 2. Contractual and management escalation

The bank should invoke the outsourcing contract: security requirements, patch/SLA obligations, right to audit, liability/indemnity clauses, escalation paths, and if necessary termination or replacement rights.

**Reasoning:** A hesitant vendor may respond to contractual consequences and formal management escalation rather than to a public disclosure threat. This also documents that the bank acted diligently, which matters for regulatory and operational-risk governance. If the vendor still refuses, the bank can require an independent code review or a jointly funded emergency fix.

## 3. Compensating technical controls

Until a proper patch exists, the bank can reduce exploitability and impact through controls such as:

- Web application firewall (WAF) or reverse-proxy rules / virtual patching;
- Network segmentation and restricting the application to necessary users and systems;
- Least privilege, strong authentication, and removal of unnecessary functionality;
- Disabling or isolating the vulnerable feature if business processes allow;
- Additional input validation or filtering at the perimeter;
- Enhanced logging, IDS/IPS signatures, and alerting for exploitation attempts;
- Rate limiting and anomaly detection.

**Reasoning:** These controls do not remove the underlying code flaw, so they are not a complete fix. But they can reduce the probability of successful exploitation and the impact if exploitation occurs. They must be tested, because a WAF rule or segmentation change may be bypassed or may break the business-critical application.

## 4. Risk reduction through architecture and operations

The bank can temporarily reduce exposure by making the application internal-only, placing it behind a zero-trust access proxy, restricting administrative interfaces, and increasing monitoring during the risk period. It can also prepare incident-response playbooks and rollback plans.

**Reasoning:** A critical vulnerability is dangerous mainly when reachable by attackers. Reducing reachability and preparing response lowers expected loss even before the vendor patches.

## 5. Risk transfer and acceptance

The bank can use cyber insurance or contractual indemnities where available, and—if remediation is delayed—formally accept the residual risk at the appropriate management level with a documented time limit and monitoring plan.

**Reasoning:** Transfer does not eliminate the technical vulnerability, and insurance may not cover all reputational or regulatory losses. Acceptance is therefore only defensible when compensating controls are in place and senior management explicitly owns the residual risk.

## 6. Regulatory and legal channels

Because this is a Swiss bank, the Information Security Officer should involve legal/compliance and follow outsourcing and operational-risk requirements. Depending on materiality, the bank may need to notify its regulator or the contractor’s supervisory channels.

**Reasoning:** Regulators expect controlled remediation, not public escalation that increases exposure. Using formal channels can also pressure the vendor while keeping the bank’s own obligations satisfied.

## Conclusion

The bank should **not** jump to full disclosure. It should combine coordinated vendor pressure, contractual escalation, compensating controls, reduced exposure, monitoring, and—if necessary—formal risk acceptance or regulatory/legal escalation. Full disclosure remains a last-resort option only after compensating controls are in place and the vulnerability is already public or actively exploited.
