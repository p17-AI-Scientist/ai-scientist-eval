# Question B: Zero-day Vulnerabilities

A zero-day vulnerability is a vulnerability unknown to the public and therefore, at least initially, without a vendor patch or widely deployed detection signature. The BND could use such purchased vulnerability information in at least the following two ways.

## Offensive use: Computer network exploitation against intelligence targets

The BND could use a purchased zero-day as part of an authorized computer network exploitation capability against foreign intelligence targets. For example, it could develop an exploit that gains initial access to a target system, installs an implant, or enables collection of intelligence that is difficult to obtain by other means.

**Reasoning:** Because the vulnerability is not public, the target has no specific patch and defenders have no public signature for it. This increases the probability of successful exploitation and can reduce the risk of immediate detection compared with using a well-known vulnerability. The value is highest when the target is otherwise hard to access and the intelligence gain justifies the cost. However, the advantage is perishable: once the vulnerability becomes public or is patched, its offensive value drops sharply. Its use also carries legal, diplomatic, and attribution risks, so it would need to be governed by the BND’s legal mandate and operational approvals.

## Defensive use: Protecting BND and government networks and improving detection

The BND could use the vulnerability information defensively by analyzing it to protect its own and other government networks. This could include developing internal mitigations, checking whether its systems are affected, creating detection signatures or monitoring rules, and—where appropriate and legally permitted—notifying the affected vendor so that a patch can be developed.

**Reasoning:** Knowledge of a zero-day allows defenders to reduce exposure before public exploitation begins. Even if the vulnerability is kept secret for operational reasons, the BND can use the technical details to audit its own software and configurations, deploy compensating controls, and prepare incident-response procedures. This lowers the risk that the same vulnerability is used against German government systems. The defensive benefit is greatest when the information is shared with the vendor or with protective security teams under appropriate confidentiality, because that enables patches and broader detection before adversaries discover the flaw.

**Conclusion:** Offensively, a purchased zero-day can provide stealthy access for intelligence collection against hard targets. Defensively, the same information can be used to harden BND/government systems and prepare detections and mitigations before the vulnerability becomes public.
