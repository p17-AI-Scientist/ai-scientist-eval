# Question C.1: Full disclosure when the vendor is hesitant (1 point)

## Short answer

A **full public disclosure** is *unlikely* to help the bank in the immediate remediation of the critical vulnerability when the vendor is reluctant to fix it. The primary benefits of disclosure – pressure on the vendor, community‑wide awareness, and coordinated patch development – are offset by the heightened risk that adversaries will learn about the flaw *before* a fix is available, exposing the bank (and other users) to exploitation.

## Detailed reasoning

1. **Goal of the Information Security Officer (ISO)**
   - The ISO must protect the confidentiality, integrity, and availability of the bank’s assets.  The dominant risk metric is the *expected loss* from a successful attack:
     \[ \text{Expected loss}= \text{Impact} \times \text{Probability of exploitation}\]
   - For a *critical* vulnerability, \(\text{Impact}\) is very high.  The ISO therefore seeks to *minimise the probability of exploitation* as quickly as possible.

2. **Effect of full disclosure on the probability of exploitation**
   - **Before disclosure**: only the pentesters and the ISO know the flaw.  The probability that a *random* attacker discovers and weaponises it is low (\(p_{pre}\approx 0\) or negligible).
   - **After full disclosure**: the details become publicly available.  Threat actors, including automated scanners, can now develop exploits.  The probability jumps to a non‑trivial value (\(p_{post}\gg p_{pre}\)).
   - The *increase* in probability outweighs any marginal pressure that disclosure exerts on the vendor (especially when the vendor has already signalled reluctance).  Hence the net expected loss *increases*.

3. **Potential benefits of disclosure
   - **Vendor pressure** – In some ecosystems, public scrutiny forces a vendor to prioritise a patch.  This works best when the vendor’s reputation, market share, or legal liability is at stake.  In a *custom* application for a single bank, the vendor’s commercial dependency on that single customer limits the effectiveness of reputational pressure.
   - **Community assistance** – Open‑source or widely deployed software can attract external contributors to develop mitigations.  Here the application is *custom* and owned by a single external contractor, so the pool of external experts is tiny; coordinated fixes are unlikely.
   - **Regulatory compliance** – Certain sectors (e.g., finance) have mandatory vulnerability‑reporting timelines.  Full disclosure can demonstrate due diligence, but regulators also expect *risk mitigation* before public release.

4. **Alternative approaches that are more effective**
   - **Coordinated (private) disclosure** – Work with the vendor under a *responsible disclosure* timeline (e.g., 30‑90 days).  The ISO can set a firm deadline, involve legal counsel, and threaten contract termination if unmet.
   - **Mitigation controls** – If the vendor refuses to patch, the ISO can implement compensating controls (network segmentation, WAF rules, intrusion‑prevention signatures, or temporary disabling of the vulnerable component) to reduce the attack surface.
   - **Escalation** – Invoke contractual clauses, invoke the bank’s legal department, or consider *termination* of the contract and replacement of the software.  This approach places the onus on the vendor without exposing the flaw publicly.

5. **Risk‑benefit summary**

| Aspect | Full disclosure | Coordinated private disclosure / mitigation |
|--------|----------------|--------------------------------------------|
| **Immediate reduction of exploitation probability** | ❌ (increases) | ✅ (maintains low probability) |
| **Vendor pressure** | ⚠️ limited for bespoke software | ✅ can be reinforced with contractual penalties |
| **Regulatory compliance** | Possible proof of good faith, but may be viewed as negligent if exploitation occurs before patch | ✅ aligns with regulator expectations of *risk mitigation* before public exposure |
| **Potential collateral damage** (other customers, reputation) | High – all users of the software become exposed | Low – only the bank is affected, and mitigations limit spread |

## Conclusion

Given the critical nature of the flaw, the bespoke nature of the application, and the vendor’s reluctance, a **full public disclosure would likely *harm* the bank more than help**.  The ISO should instead pursue *private, coordinated* disclosure combined with contractual enforcement and immediate compensating security controls to protect the bank while pressuring the vendor to deliver a fix.

---

*Prepared for the University Network Security exam – “Security Ecosystem, Evasion Modeling, Detections Failures and Endpoint Security”.*