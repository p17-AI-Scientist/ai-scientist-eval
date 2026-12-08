Yes. Full disclosure is only one possible pressure tactic and is usually the worst option for a business-critical customized application. As Information Security Officer, I would pursue several other measures, preferably in combination.

1. **Compensating technical controls.** Until a patch exists, I would reduce exploitability by placing the application behind a web application firewall (WAF) or intrusion prevention system with virtual patching, restricting access by network segmentation, allowing only necessary source IP ranges, enforcing strong authentication and least privilege, and disabling or isolating the vulnerable function if feasible. These controls do not remove the defect, but they lower the probability and impact of exploitation.

2. **Enhanced monitoring and detection.** I would add targeted logging, alerting, and threat hunting around the vulnerable component, and review indicators of exploitation. Early detection reduces the damage an attacker can cause before a fix is deployed.

3. **Contractual and management escalation.** The bank should invoke the support and security clauses of the contract, formally demand a remediation plan and deadline, and escalate to senior management of both organizations. If the contractor is hesitant, the bank can apply contractual remedies such as penalties, withholding acceptance, or requiring the contractor to bear the cost of compensating controls. This creates pressure without publicly exposing the bank’s system.

4. **Coordinated disclosure.** Instead of full disclosure, the bank can use coordinated disclosure with the vendor, a national CERT, or the Swiss reporting authorities. This gives the vendor a defined deadline and external expert pressure while keeping details restricted. It also allows the bank to coordinate patching and mitigation before any public information is released.

5. **Regulatory and supervisory notification.** Because this is a Swiss bank with a business-critical system, the bank may have obligations to notify its regulator or a CERT under a controlled process. This can increase pressure on the vendor and ensure the bank’s response is documented and governed.

6. **Risk acceptance with formal sign-off.** If a patch cannot be obtained quickly, the residual risk should be documented, measured, and accepted at the appropriate management level. This does not eliminate the risk, but it ensures the bank makes an informed decision rather than relying on disclosure.

7. **Longer-term vendor and architecture measures.** The bank can require source-code escrow, the right to audit, or the right to have a third party fix the code. It can also plan to replace the component or reimplement the vulnerable function internally. These measures address the root cause of vendor dependency.

In summary, the bank has effective alternatives to full disclosure: **technical mitigation, monitoring, contractual escalation, coordinated disclosure, regulatory notification, formal risk acceptance, and long-term vendor/architecture changes**. These options protect the bank’s critical system while still applying pressure on the contractor, and they avoid the main drawback of full disclosure—publicly identifying a vulnerable bespoke banking application before it can be fixed.
