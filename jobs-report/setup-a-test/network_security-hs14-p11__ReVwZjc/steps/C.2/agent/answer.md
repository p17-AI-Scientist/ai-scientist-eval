Yes. Full disclosure is only one end of the disclosure spectrum, and for a business-critical customized banking application it is usually the least attractive. The bank has several other options, which can be combined:

1. **Coordinated disclosure with the vendor and a trusted coordinator.**  
   The bank can agree a private disclosure timeline with the contractor and involve a national CERT/NCSC or an equivalent coordination body. This preserves pressure on the vendor—through a fixed remediation deadline and independent oversight—while keeping exploit details out of public hands until a patch is available. It is more controlled than full disclosure and reduces the window in which the bank’s own system is exposed.

2. **Contractual and commercial escalation.**  
   The bank can invoke security, patch-management, and SLA clauses in the contractor agreement, escalate to senior vendor management, withhold acceptance or payments where contractually permitted, and require a root-cause analysis and remediation plan. Because the application is customized for the bank, the bank may also have source-code escrow or audit rights. These measures target the vendor’s incentive to fix the issue without publicly exposing the vulnerability.

3. **Compensating technical controls.**  
   Until a vendor fix is deployed, the bank can reduce exploitability through virtual patching and layered controls: WAF/IPS rules, input validation at the perimeter, network segmentation, restrictive firewall rules, least-privilege service accounts, MFA, and enhanced logging. These do not remove the underlying defect, but they lower the probability and impact of exploitation and are standard risk-mitigation measures in banking environments.

4. **Reduction of attack surface and exposure.**  
   The bank can restrict the application to necessary users and networks, remove internet exposure, disable unused functionality, and isolate the application from high-value systems. This is effective because many exploits require reachable interfaces or specific features; reducing exposure buys time for remediation.

5. **Enhanced detection and incident response.**  
   The bank can add targeted monitoring, threat hunting, and IDS signatures for attempted exploitation, and prepare a contingency plan for compromise. Early detection does not prevent the vulnerability, but it limits damage and supports regulatory notification obligations.

6. **Risk governance, transfer, and temporary acceptance.**  
   The bank can document the residual risk, set a formal acceptance with a deadline, and consider cyber-insurance or contractual indemnities where available. This is not a technical fix, but it is a legitimate risk-management option when remediation is delayed.

7. **Legal and regulatory channels.**  
   If the vendor remains negligent, the bank can pursue legal remedies or report the matter through supervisory channels, subject to applicable Swiss banking and data-protection law. This can create pressure without public disclosure.

In short, coordinated disclosure, contractual escalation, compensating controls, exposure reduction, detection, and formal risk governance give the bank meaningful mitigation options. Full disclosure should be reserved for the case where coordinated disclosure and contractual remedies have failed and the public-interest benefit clearly outweighs the added risk to the bank.
