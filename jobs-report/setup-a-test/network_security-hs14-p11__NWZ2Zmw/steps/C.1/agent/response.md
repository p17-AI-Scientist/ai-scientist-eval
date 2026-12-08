

**Direct Answer:** No, full disclosure will not help in this scenario and would likely exacerbate the security, regulatory, and business risks.

**Rigorous Reasoning:**

1. **Immediate Expansion of the Attack Surface:** Full disclosure publicly releases technical details, impact scope, and often proof-of-concept (PoC) code before a patch or mitigating control is available. For a business-critical application, this immediately arms threat actors with a reliable exploitation path. The bank's systems would remain exposed during the disclosure-to-fix window, significantly increasing the probability of active compromise, data exfiltration, or service disruption.

2. **Ineffectiveness Against Custom/Proprietary Software:** The efficacy of full disclosure relies heavily on collective market pressure. When a vulnerability affects a widely adopted open-source or commercial product, user backlash, media scrutiny, and ecosystem competition often force rapid remediation. Customized enterprise software lacks this broad user base; public exposure generates minimal external pressure and may instead trigger contractual defensiveness, legal threats, or support termination from the vendor, hindering rather than accelerating remediation.

3. **Regulatory and Compliance Exposure:** As a Swiss bank, the organization operates under strict FINMA guidelines, data protection laws, and industry confidentiality standards. Premature public disclosure of a critical vulnerability in a production application can be construed as inadequate risk management, potentially triggering regulatory audits, financial penalties, and severe reputational damage. Banking sector expectations prioritize confidentiality and coordinated mitigation over public transparency for critical infrastructure flaws.

4. **Superior Strategic Alternatives Exist:** Responsible/private disclosure combined with contractual escalation, compensating controls (e.g., network segmentation, WAF rules, temporary access restrictions, or service degradation), and third-party engineering support provides a controlled path to remediation. These methods preserve the vulnerability as a managed risk, maintain vendor cooperation, and align with banking compliance standards while systematically closing the exploit gap.

**Conclusion:** Full disclosure is a blunt instrument optimized for open ecosystems and long-term industry improvement, not for time-sensitive remediation of proprietary, business-critical banking applications. In this context, it introduces unacceptable immediate risk without guaranteeing vendor action. A coordinated vulnerability disclosure (CVD) approach, backed by contractual leverage and technical compensating controls, is the only secure and compliant strategy.