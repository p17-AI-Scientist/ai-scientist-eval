

**Direct Answer:** Yes, multiple effective risk mitigation options exist that do not require full disclosure. In a regulated banking environment, the objective is to reduce exploitability through technical, managerial, and contractual controls while preserving confidentiality and operational continuity.

**Technical Compensating Controls:**
- *Virtual Patching via WAF/IPS:* Deploy Web Application Firewall (WAF) and Intrusion Prevention System (IPS) rules tailored to the specific exploitation pattern. Modern WAFs can block malicious payloads, malformed requests, or API endpoints associated with the flaw, effectively neutralizing the threat without modifying application code.
- *Network Segmentation & Micro-segmentation:* Isolate the vulnerable application in a strictly controlled network zone. Restrict ingress/egress traffic to authorized IPs, enforce mutual TLS, and disable unnecessary ports/services. This contains the blast radius and prevents lateral movement if exploitation occurs.
- *Feature Deactivation or Business Process Redesign:* Temporarily disable the vulnerable module or input vector. Redesign internal workflows to route data through alternative, secure channels. Eliminating the exploitable surface immediately reduces risk to zero for that function while preserving core operations.

**Contractual & Vendor Management Leverage:**
- *Formal Escalation & Contract Enforcement:* Invoke security clauses embedded in the vendor agreement (e.g., mandatory patch SLAs, security certification requirements, liability provisions, or penalty structures). Engage procurement and legal teams to formally document the risk and demand an emergency hotfix or compensating action.
- *Third-Party Remediation or Source Code Escrow:* If the vendor remains uncooperative, engage a certified independent security firm to audit the codebase and develop a custom mitigation or patch. For customized applications, contracts often include source code escrow provisions that can be triggered during security crises, allowing internal or third-party engineering teams to remediate the flaw.
- *Financial & Service Negotiation:* Suspend pending payments, demand service credits, or initiate termination clauses tied to unresolved critical vulnerabilities. Vendors typically respond directly to financial leverage and contractual penalties.

**Operational & Governance Enhancements:**
- *Enhanced Monitoring & Targeted Detection:* Implement SIEM correlation rules, EDR/XDR behavioral analytics, and threat hunting procedures specifically focused on indicators of exploitation. Increase audit logging, enforce strict access controls (e.g., privileged access management, just-in-time access), and prepare dedicated incident response playbooks for rapid containment.
- *Formal Risk Acceptance & Executive Governance:* If technical controls cannot fully eliminate the risk, conduct a formal risk assessment, document compensating measures, and present the residual risk to the bank’s risk committee or board for formal acceptance. This satisfies FINMA and Swiss regulatory requirements for auditability, transparency, and governance while avoiding public exposure.

**Private Coordination & Sector Collaboration:**
- *Coordinated Vulnerability Disclosure (CVD) under NDA:* Maintain private engagement with the vendor to secure a remediation timeline while signing strict confidentiality agreements. Share anonymized threat intelligence or exploitation indicators with banking-sector Information Sharing and Analysis Centers (e.g., FS-ISAC) to improve sector-wide detection without triggering public disclosure.

**Conclusion:** Full disclosure introduces unnecessary public exposure and accelerates exploitation against an unpatched, business-critical system. A layered mitigation strategy combining virtual patching, network isolation, contractual escalation, enhanced monitoring, and formal risk governance provides immediate, measurable risk reduction. This approach aligns with Swiss banking regulatory expectations, preserves vendor engagement where possible, and maintains the confidentiality required for critical financial infrastructure.